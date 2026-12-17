#!/usr/bin/env python3
"""run_evals.py — Execute eval cases and score."""
import argparse
import json
import sys
from pathlib import Path
import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).parent))
from lib import loader, providers

EVALS_DIR = REPO_ROOT / "_meta" / "orchestration" / "evals" / "cases"
JUDGE_SYSTEM = """You are an eval judge. For each rubric item:
- 1.0 fully satisfied
- 0.5 partially
- 0.0 not satisfied
Return ONLY valid JSON."""


def run_role(role_id, override=None):
    case_file = EVALS_DIR / f"{role_id}.yaml"
    if not case_file.exists():
        print(f"❌ No cases: {role_id}")
        return None
    data = yaml.safe_load(case_file.read_text(encoding="utf-8"))
    cases = data.get("cases", [])
    results = []
    for case in cases:
        print(f"▶ {case['id']} …", end=" ", flush=True)
        result = _run_case(role_id, case, override)
        results.append(result)
        print(f"{'PASS' if result['pass'] else 'FAIL'} ({result['score']:.2f})")
    mean = sum(r["score"] for r in results) / len(results)
    pr = sum(1 for r in results if r["pass"]) / len(results)
    print(f"\n=== {role_id} ===\n  Cases: {len(results)}\n  Mean: {mean:.3f}\n  Pass: {pr*100:.1f}%")
    return results


def _run_case(role_id, case, override):
    out = _invoke_agent(role_id, case["input"], override)
    scores = _judge(out, case["rubric"])
    tw = sum(r["weight"] for r in case["rubric"])
    ws = sum(
        next((js["score"] for js in scores if js["rubric_id"] == r["id"]), 0.0) * r["weight"]
        for r in case["rubric"]
    )
    s = ws / tw if tw else 0.0
    return {"case_id": case["id"], "score": s, "pass": s >= case.get("min_score", 0.8)}


def _invoke_agent(role_id, input_text, override):
    roles = loader.load_roles()
    role = roles.get(role_id)
    if not role:
        return f"(role missing: {role_id})"
    models = loader.load_models()
    prov, mid = _select(role, models, override)
    from lib import prompts
    sysmsg = prompts.build_system(role, {"task_id": "eval", "project": "eval", "type": "eval", "brief": input_text, "current_stage": "eval"})
    try:
        return providers.call(prov, mid, sysmsg, [{"role": "user", "content": input_text}])["content"]
    except Exception as e:
        return f"(error: {e})"


def _judge(output, rubric):
    rubric_text = "\n".join(f"- {r['id']}: {r['description']}" for r in rubric)
    user = f"## Output\n{output}\n\n## Rubric\n{rubric_text}\n\nReturn JSON."
    models = loader.load_models()
    prov, mid = _select({"tier": "C"}, models)
    try:
        resp = providers.call(prov, mid, JUDGE_SYSTEM, [{"role": "user", "content": user}])
        data = json.loads(resp["content"])
        return data.get("scores", [])
    except Exception:
        return [{"rubric_id": r["id"], "score": 0.0} for r in rubric]


def _select(role, models, override=None):
    if override:
        p, m = override.split("/", 1)
        return p, m
    tier = role.get("tier", "B")
    pref = models.get("selection", {}).get(f"tier_{tier.lower()}_preferred", [])
    for mid in pref:
        for pr in models.get("providers", []):
            for m in pr.get("models", []):
                if m["id"] == mid:
                    return pr["id"], mid
    raise RuntimeError(f"No model for tier {tier}")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--role")
    p.add_argument("--all", action="store_true")
    p.add_argument("--model")
    args = p.parse_args()
    roles = sorted(f.stem for f in EVALS_DIR.glob("*.yaml")) if args.all else [args.role]
    for r in roles:
        run_role(r, args.model)


if __name__ == "__main__":
    main()
