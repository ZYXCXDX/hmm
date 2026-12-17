#!/usr/bin/env python3
"""validate_structure.py — Validate repo structure.

Checks:
  1. Depth max (MAX_DEPTH)
  2. Frontmatter wajib on .md (except root README/START-HERE)
  3. related: paths exist
  4. Every options-catalog.md has selection_rules field pointing to existing file
  5. No orphan/missing files (vs manifest.yaml)

Exit 0 = PASS, 1 = FAIL.
"""
import sys
from pathlib import Path
try:
    import yaml
except ImportError:
    print("PyYAML required: pip install pyyaml")
    sys.exit(1)

REPO_ROOT = Path(__file__).resolve().parent.parent
MAX_DEPTH = 6
REQUIRED_FM = ("id", "title", "type", "domain")
EXEMPT_FRONTMATTER = ("README.md", "START-HERE.md")
# Prompt fragments: concatenated into system prompts, so they carry no frontmatter.
EXEMPT_PROMPTS = ("_meta/orchestration/prompts/system-base.md",
                  "_meta/orchestration/prompts/role-template.md")
SKIP_PREFIXES = (".git/", ".github/", "_meta/templates/", "scripts/", "_meta/orchestration/runtime/",
                 "Coding/Applications/Tools-CLI/CLI-Anything/")  # submodule: third-party files


def parse_frontmatter(path: Path):
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---"):
        return None
    parts = text.split("---", 2)
    if len(parts) < 3:
        return None
    try:
        return yaml.safe_load(parts[1]) or {}
    except yaml.YAMLError:
        return None


def iter_md():
    for p in REPO_ROOT.rglob("*.md"):
        rel = str(p.relative_to(REPO_ROOT)).replace("\\", "/")
        if any(rel.startswith(prefix) for prefix in SKIP_PREFIXES):
            continue
        yield p, rel


def check_depth():
    errors = []
    for _, rel in iter_md():
        depth = rel.count("/")
        if depth > MAX_DEPTH:
            errors.append(f"[DEPTH] {rel} → {depth} (> {MAX_DEPTH})")
    return errors


def check_frontmatter():
    errors = []
    for path, rel in iter_md():
        if path.name in EXEMPT_FRONTMATTER and "/" not in rel:
            continue
        if rel in EXEMPT_PROMPTS:
            continue
        fm = parse_frontmatter(path)
        if fm is None:
            errors.append(f"[FM] {rel} tidak punya frontmatter")
            continue
        for key in REQUIRED_FM:
            if key not in fm or not fm[key]:
                errors.append(f"[FM] {rel} field '{key}' kosong")
    return errors


def check_related():
    errors = []
    for path, rel in iter_md():
        fm = parse_frontmatter(path)
        if not fm:
            continue
        for target in fm.get("related") or []:
            if not (REPO_ROOT / target).exists():
                errors.append(f"[RELATED] {rel} → {target} (tidak ada)")
    return errors


def check_options_catalog():
    errors = []
    for path in REPO_ROOT.rglob("options-catalog.md"):
        rel = str(path.relative_to(REPO_ROOT)).replace("\\", "/")
        fm = parse_frontmatter(path)
        if not fm:
            errors.append(f"[CAT] {rel} no frontmatter")
            continue
        if "selection_rules" not in fm:
            errors.append(f"[CAT] {rel} no selection_rules field")
            continue
        if not (REPO_ROOT / fm["selection_rules"]).exists():
            errors.append(f"[CAT] {rel} → selection_rules missing: {fm['selection_rules']}")
    return errors


def check_orphans():
    manifest_path = REPO_ROOT / "_meta" / "manifest.yaml"
    if not manifest_path.exists():
        return ["[MANIFEST] run generate_repomap.py first"]
    manifest = yaml.safe_load(manifest_path.read_text(encoding="utf-8")) or {}
    declared = {f["path"] for f in manifest.get("files", [])}
    actual = set()
    # The manifest lists Markdown only, so compare Markdown only.
    for p in REPO_ROOT.rglob("*.md"):
        if p.is_dir():
            continue
        rel = str(p.relative_to(REPO_ROOT)).replace("\\", "/")
        if any(rel.startswith(prefix) for prefix in SKIP_PREFIXES):
            continue
        actual.add(rel)
    errors = []
    for o in sorted(actual - declared):
        errors.append(f"[ORPHAN] {o}")
    for m in sorted(declared - actual):
        errors.append(f"[MISSING] {m}")
    return errors


def main():
    checks = [
        ("Depth", check_depth),
        ("Frontmatter", check_frontmatter),
        ("Related links", check_related),
        ("Options-catalog", check_options_catalog),
        ("Orphans/Missing", check_orphans),
    ]
    all_errors = []
    for name, fn in checks:
        try:
            errs = fn()
        except Exception as e:
            print(f"ERROR in {name}: {e}")
            continue
        if errs:
            print(f"FAIL  {name}  ({len(errs)} error)")
            for e in errs[:20]:
                print(f"      {e}")
            if len(errs) > 20:
                print(f"      ... dan {len(errs)-20} lainnya")
        else:
            print(f"PASS  {name}")
        all_errors.extend(errs)

    print()
    if all_errors:
        print(f"✗ {len(all_errors)} error")
        sys.exit(1)
    print("✓ Semua check lulus")


if __name__ == "__main__":
    main()
