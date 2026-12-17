"""Handoff validation (extensible)."""
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent.parent


def validate(task, role, result):
    errors = []
    if not result.get("content") and not result.get("files_written"):
        errors.append("No output")
    if role["id"] != "orchestrator" and not result.get("files_written"):
        errors.append("No files written")
    return errors


def validate_artifacts(task, stage):
    return [
        f"Missing: {rel}"
        for rel in stage.get("artifacts_written", [])
        if not (REPO_ROOT / rel).exists()
    ]
