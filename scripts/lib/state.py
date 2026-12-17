"""Task state management."""
import yaml
from datetime import datetime, timezone
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
TASKS_DIR = REPO_ROOT / "_meta" / "orchestration" / "runtime" / "tasks"


def _now():
    return datetime.now(timezone.utc).isoformat()


def create(task_type, project, brief, workflow, stages):
    task_id = f"{datetime.now().strftime('%Y%m%d-%H%M%S')}-{project}"
    task = {
        "task_id": task_id, "type": task_type, "project": project,
        "brief": brief, "workflow": workflow, "status": "pending",
        "current_stage": stages[0]["id"] if stages else None,
        "created_at": _now(), "updated_at": _now(),
        "stages": [
            {"id": s["id"], "role": s["role"], "tier": s.get("tier", "B"),
             "parallel_group": s.get("parallel_group"), "status": "pending",
             "model": None, "started_at": None, "completed_at": None,
             "artifacts_written": [], "error": None}
            for s in stages
        ],
    }
    TASKS_DIR.mkdir(parents=True, exist_ok=True)
    (TASKS_DIR / f"{task_id}.yaml").write_text(
        yaml.safe_dump(task, sort_keys=False, allow_unicode=True), encoding="utf-8"
    )
    return task


def load(task_id):
    p = TASKS_DIR / f"{task_id}.yaml"
    return yaml.safe_load(p.read_text(encoding="utf-8")) if p.exists() else None


def save(task):
    task["updated_at"] = _now()
    (TASKS_DIR / f"{task['task_id']}.yaml").write_text(
        yaml.safe_dump(task, sort_keys=False, allow_unicode=True), encoding="utf-8"
    )


def list_tasks():
    if not TASKS_DIR.exists():
        return []
    return [yaml.safe_load(p.read_text(encoding="utf-8")) for p in sorted(TASKS_DIR.glob("*.yaml"))]


def update_stage(task, stage_id, **kwargs):
    for s in task["stages"]:
        if s["id"] == stage_id:
            s.update(kwargs)
            break
    save(task)
