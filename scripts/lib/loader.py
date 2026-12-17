"""Load YAML configuration files."""
import yaml
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
ORCH_DIR = REPO_ROOT / "_meta" / "orchestration"


def _load(p):
    if not p.exists():
        return {}
    return yaml.safe_load(p.read_text(encoding="utf-8")) or {}


def load_config():
    return _load(ORCH_DIR / "config.yaml")


def load_routing():
    return _load(ORCH_DIR / "routing.yaml")


def load_roles():
    data = _load(ORCH_DIR / "roles.yaml")
    return {r["id"]: r for r in data.get("roles", [])}


def load_models():
    return _load(ORCH_DIR / "models.yaml")


def load_workflow_stages(workflow_id):
    p = ORCH_DIR / "workflows" / f"{workflow_id}.stages.yaml"
    return _load(p).get("stages", [])
