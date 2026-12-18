"""Execute workflow stages sequentially (MVP)."""
import logging
import re
from datetime import datetime, timezone
from pathlib import Path

from lib import loader, prompts, providers, state

log = logging.getLogger(__name__)
REPO_ROOT = Path(__file__).resolve().parent.parent.parent
WORKSPACE = REPO_ROOT / "workspace"

WRITE_TOOL = {"name": "write_file", "description": "Write to file",
              "input_schema": {"type": "object", "properties": {
                  "path": {"type": "string"}, "content": {"type": "string"}},
                  "required": ["path", "content"]}}
READ_TOOL = {"name": "read_file", "description": "Read file",
             "input_schema": {"type": "object", "properties": {
                 "path": {"type": "string"}}, "required": ["path"]}}


def run(task):
    roles = loader.load_roles()
    models = loader.load_models()
    config = loader.load_config()
    for stage in task["stages"]:
        if stage["status"] == "done":
            continue
        if stage["status"] == "failed":
            log.error("Previous failed; abort")
            break
        _run_stage(task, stage, roles, models, config)
    task["status"] = "done" if all(s["status"] == "done" for s in task["stages"]) else "failed"
    state.save(task)
    print(f"✓ {task['task_id']} → {task['status']}")


def _run_stage(task, stage, roles, models, config):
    role = roles.get(stage["role"])
    if not role:
        state.update_stage(task, stage["id"], status="failed", error=f"role missing")
        return
    print(f"▶ {stage['id']} → {stage['role']}")
    state.update_stage(task, stage["id"], status="in_progress", started_at=_now())
    task["current_stage"] = stage["id"]
    state.save(task)
    prov, mid = _select(role, models)
    state.update_stage(task, stage["id"], model=f"{prov}/{mid}")
    sysmsg = prompts.build_system(role, task)
    arts = [a for s in task["stages"] if s["status"] == "done" for a in s.get("artifacts_written", [])]
    msgs = prompts.build_messages(task, role, arts)
    ws = WORKSPACE / task["project"]
    ws.mkdir(parents=True, exist_ok=True)
    try:
        result = _loop(prov, mid, sysmsg, msgs, ws, task, role, config,
                       config.get("runtime", {}).get("tool_loop_max_iterations", 20))
    except Exception as e:
        log.exception("failed")
        state.update_stage(task, stage["id"], status="failed", error=str(e), completed_at=_now())
        return
    state.update_stage(task, stage["id"], status="done",
                      completed_at=_now(), artifacts_written=result["files_written"])
    print(f"  ✓ {len(result['files_written'])} files")


def _loop(prov, model, sysmsg, msgs, ws, task, role, config, max_iter):
    files = []
    msgs = list(msgs)
    for _ in range(max_iter):
        resp = providers.call(prov, model, sysmsg, msgs, tools=[WRITE_TOOL, READ_TOOL])
        if not resp["tool_calls"]:
            return {"content": resp["content"], "files_written": files}
        ac = [{"type": "text", "text": resp["content"]}] if resp["content"] else []
        for tc in resp["tool_calls"]:
            ac.append({"type": "tool_use", "id": tc["id"], "name": tc["name"], "input": tc["args"]})
        msgs.append({"role": "assistant", "content": ac})
        tr = []
        for tc in resp["tool_calls"]:
            if tc["name"] == "write_file":
                full, err = resolve(task, role, config, tc["args"]["path"], "write")
                if full is None:
                    tr.append({"type": "tool_result", "tool_use_id": tc["id"],
                              "content": f"ERROR: {err}"})
                    continue
                full.parent.mkdir(parents=True, exist_ok=True)
                full.write_text(tc["args"]["content"], encoding="utf-8")
                files.append(str(full.relative_to(REPO_ROOT)))
                tr.append({"type": "tool_result", "tool_use_id": tc["id"],
                          "content": f"OK: wrote {tc['args']['path']}"})
            elif tc["name"] == "read_file":
                full, err = resolve(task, role, config, tc["args"]["path"], "read")
                if full is None:
                    tr.append({"type": "tool_result", "tool_use_id": tc["id"],
                              "content": f"ERROR: {err}"})
                elif full.is_file():
                    tr.append({"type": "tool_result", "tool_use_id": tc["id"],
                              "content": full.read_text(encoding="utf-8")[:50000]})
                else:
                    tr.append({"type": "tool_result", "tool_use_id": tc["id"],
                              "content": "ERROR: not found"})
        msgs.append({"role": "user", "content": tr})
    raise RuntimeError(f"loop exceeded {max_iter}")


def _glob(pattern):
    """Glob -> regex: '**' crosses folders, '*' and '?' stay inside one folder."""
    out, i = "", 0
    while i < len(pattern):
        if pattern.startswith("**/", i):
            out += "(?:.*/)?"; i += 3
        elif pattern.startswith("**", i):
            out += ".*"; i += 2
        elif pattern[i] == "*":
            out += "[^/]*"; i += 1
        elif pattern[i] == "?":
            out += "[^/]"; i += 1
        else:
            out += re.escape(pattern[i]); i += 1
    return re.compile(out + r"\Z")


def _match(rel, patterns, project):
    return any(_glob(p.replace("<project>", project)).match(rel) for p in patterns or [])


def resolve(task, role, config, raw, mode):
    """Map a tool path to a real file, enforcing role permissions.

    A path is either workspace-relative (the default, as the prompt says) or a
    repo-relative path the role is explicitly allowed to write (e.g. its task state).
    Returns (Path, None) or (None, reason).
    """
    project = task["project"]
    rel = str(raw).replace("\\", "/").lstrip("/")
    if not rel or "\x00" in rel:
        return None, "empty path"
    parts = rel.split("/")
    if ".." in parts:
        return None, "path traversal not allowed"
    ws_rel = f"workspace/{project}/{rel}"
    perms = role.get("write", []) if mode == "write" else role.get("read", []) + role.get("write", [])
    # Prefer the workspace-relative reading; accept a repo-relative path only if it is
    # explicitly listed for this role.
    if _match(ws_rel, perms, project):
        repo_rel = ws_rel
    elif _match(rel, perms, project):
        repo_rel = rel
    else:
        return None, f"role '{role['id']}' may not {mode} '{rel}'"
    if _match(repo_rel, role.get("forbidden", []), project) or _match(ws_rel, role.get("forbidden", []), project):
        return None, f"'{rel}' is forbidden for role '{role['id']}'"
    safety = config.get("safety", {})
    if mode == "write":
        if _match(repo_rel, safety.get("protected_paths", []), project):
            return None, f"'{rel}' is a protected path"
        allowed = safety.get("allowed_write_prefixes", ["workspace/"])
        if not any(repo_rel.startswith(a) for a in allowed):
            return None, f"'{rel}' is outside the allowed write areas"
    full = (REPO_ROOT / repo_rel).resolve()
    root = REPO_ROOT.resolve()
    ws_root = (WORKSPACE / project).resolve()
    inside = full.is_relative_to(ws_root) or full.is_relative_to(
        root / "_meta" / "orchestration" / "runtime")
    if not inside:
        return None, "path escapes the workspace"
    return full, None


def _select(role, models):
    tier = role.get("tier", "B")
    pref = models.get("selection", {}).get(f"tier_{tier.lower()}_preferred", [])
    for mid in pref:
        for pr in models.get("providers", []):
            for m in pr.get("models", []):
                if m["id"] == mid:
                    return pr["id"], mid
    fb = {"A": "B", "B": "C", "C": None}.get(tier)
    if fb:
        return _select({**role, "tier": fb}, models)
    raise RuntimeError(f"No model for tier {tier}")


def _now():
    return datetime.now(timezone.utc).isoformat()
