"""Route task → workflow."""


def route(routing, task_type, brief):
    if not routing:
        return None
    entries = routing.get("routing", [])
    # 1. An explicit task type (CLI argument) always wins over keyword guessing.
    for entry in entries:
        if _strip(entry.get("workflow", "")) == task_type:
            return _from_entry(entry)
    # 2. Otherwise (e.g. type "auto"), fall back to keywords in the brief.
    brief_lower = (brief or "").lower()
    for entry in entries:
        trig = entry.get("trigger", {})
        if trig.get("type") == "task":
            if any(kw.lower() in brief_lower for kw in trig.get("keywords", [])):
                return _from_entry(entry)
    fb = routing.get("fallback", {})
    if fb.get("default_workflow"):
        return {"workflow_id": _strip(fb["default_workflow"]), "trigger": "fallback"}
    return None


def _from_entry(e):
    return {"workflow_id": _strip(e.get("workflow", "")), "trigger": e.get("trigger", {}).get("keywords", [])}


def _strip(p):
    if "/" in p:
        p = p.rsplit("/", 1)[-1]
    if p.endswith(".md"):
        p = p[:-3]
    return p
