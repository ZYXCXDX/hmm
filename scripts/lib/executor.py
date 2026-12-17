"""Execute workflow stages sequentially (MVP)."""
import logging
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
        result = _loop(prov, mid, sysmsg, msgs, ws, task, role,
                       config.get("runtime", {}).get("tool_loop_max_iterations", 20))
    except Exception as e:
        log.exception("failed")
        state.update_stage(task, stage["id"], status="failed", error=str(e), completed_at=_now())
        return
    state.update_stage(task, stage["id"], status="done",
                      completed_at=_now(), artifacts_written=result["files_written"])
    print(f"  ✓ {len(result['files_written'])} files")


def _loop(prov, model, sysmsg, msgs, ws, task, role, max_iter):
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
                full = _safe(ws, tc["args"]["path"])
                if full is None:
                    tr.append({"type": "tool_result", "tool_use_id": tc["id"],
                              "content": "ERROR: path not allowed"})
                    continue
                full.parent.mkdir(parents=True, exist_ok=True)
                full.write_text(tc["args"]["content"], encoding="utf-8")
                files.append(str(full.relative_to(REPO_ROOT)))
                tr.append({"type": "tool_result", "tool_use_id": tc["id"],
                          "content": f"OK: wrote {tc['args']['path']}"})
            elif tc["name"] == "read_file":
                full = ws / tc["args"]["path"]
                if full.exists():
                    tr.append({"type": "tool_result", "tool_use_id": tc["id"],
                              "content": full.read_text(encoding="utf-8")[:50000]})
                else:
                    tr.append({"type": "tool_result", "tool_use_id": tc["id"],
                              "content": "ERROR: not found"})
        msgs.append({"role": "user", "content": tr})
    raise RuntimeError(f"loop exceeded {max_iter}")


def _safe(ws, rel):
    rel = rel.lstrip("/").replace("\\", "/")
    full = (ws / rel).resolve()
    if not str(full).startswith(str(ws.resolve())):
        return None
    return full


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
