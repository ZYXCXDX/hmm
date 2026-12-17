"""Prompt building for agents."""
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
PROMPTS_DIR = REPO_ROOT / "_meta" / "orchestration" / "prompts"


def build_system(role, task):
    parts = []
    base = PROMPTS_DIR / "system-base.md"
    if base.exists():
        parts.append(base.read_text(encoding="utf-8"))
    tmpl = PROMPTS_DIR / "role-template.md"
    if tmpl.exists():
        t = tmpl.read_text(encoding="utf-8")
        parts.append(t.format(
            role_id=role["id"], role_name=role.get("name", role["id"]),
            tier=role.get("tier", "B"), description=role.get("description", ""),
            prompt_hint=role.get("prompt_hint", ""),
            read_paths=_fmt(role.get("read", [])),
            write_paths=_fmt(role.get("write", [])),
            forbidden_paths=_fmt(role.get("forbidden", [])),
        ))
    rp = PROMPTS_DIR / "roles" / f"{role['id']}.md"
    if rp.exists():
        parts.append(rp.read_text(encoding="utf-8"))
    return "\n\n---\n\n".join(p for p in parts if p).strip()


def build_messages(task, role, artifacts):
    al = "\n".join(f"- `{a}`" for a in artifacts) if artifacts else "(none yet)"
    content = f"""## Task Context
- Task ID: `{task['task_id']}`
- Project: `{task['project']}`
- Type: `{task['type']}`
- Brief: {task['brief'] or '(none)'}
- Stage: `{task['current_stage']}`

## Artifacts
{al}
"""
    return [{"role": "user", "content": content}]


def _fmt(paths):
    return "\n".join(f"- `{p}`" for p in paths) if paths else "- (none)"
