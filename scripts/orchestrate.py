#!/usr/bin/env python3
"""orchestrate.py — CLI for AI agent orchestration runtime.

Commands:
  run <type> --project <slug> [--brief ...] [--dry-run]
  status <task-id>
  resume <task-id>
  list
"""
import argparse
import re
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).parent))

from lib import loader, router, state, executor


SLUG = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]*$")


def cmd_run(args):
    if not SLUG.match(args.project) or ".." in args.project:
        print("❌ --project must be a plain name (letters, digits, . _ -)")
        return 1
    routing = loader.load_routing()
    matched = router.route(routing, args.type, args.brief)
    if not matched:
        print(f"❌ No workflow matched")
        return 1
    stages = loader.load_workflow_stages(matched["workflow_id"])
    if not stages:
        print(f"❌ Stages not found: {matched['workflow_id']}")
        return 1
    task = state.create(args.type, args.project, args.brief, matched["workflow_id"], stages)
    print(f"✓ Task: {task['task_id']} ({len(stages)} stages)")
    if args.dry_run:
        for s in task["stages"]:
            print(f"  - {s['id']:<25} {s['role']:<30} tier={s['tier']}")
        return 0
    executor.run(task)
    return 0


def cmd_status(args):
    task = state.load(args.task_id)
    if not task:
        print(f"❌ Not found: {args.task_id}")
        return 1
    icons = {"pending": "⏳", "in_progress": "▶", "done": "✓", "failed": "✗", "skipped": "⊘"}
    print(f"Task: {task['task_id']}\nStatus: {task['status']}\nStage: {task['current_stage']}")
    for s in task["stages"]:
        print(f"  {icons.get(s['status'],'?')}  {s['id']:<25} {s['role']:<30} {s['status']}")
    return 0


def cmd_resume(args):
    task = state.load(args.task_id)
    if not task:
        print(f"❌ Not found")
        return 1
    executor.run(task)
    return 0


def cmd_list(args):
    tasks = state.list_tasks()
    for t in tasks:
        print(f"{t['task_id']:<40} {t['type']:<18} {t['status']:<12} {t['current_stage'] or '-':<25}")
    return 0


def main():
    p = argparse.ArgumentParser()
    sub = p.add_subparsers(dest="cmd", required=True)
    pr = sub.add_parser("run")
    pr.add_argument("type", choices=["new-project", "new-feature", "bug-fix", "security-audit"])
    pr.add_argument("--project", required=True)
    pr.add_argument("--brief", default="")
    pr.add_argument("--dry-run", action="store_true")
    pr.set_defaults(func=cmd_run)
    ps = sub.add_parser("status"); ps.add_argument("task_id"); ps.set_defaults(func=cmd_status)
    pres = sub.add_parser("resume"); pres.add_argument("task_id"); pres.set_defaults(func=cmd_resume)
    pl = sub.add_parser("list"); pl.set_defaults(func=cmd_list)
    args = p.parse_args()
    sys.exit(args.func(args))


if __name__ == "__main__":
    main()
