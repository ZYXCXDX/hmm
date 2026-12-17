"""Route task → workflow."""


def route(routing, task_type, brief):
    if not routing:
        return None
    brief_lower = (brief or "").lower()
    for entry in routing.get("routing", []):
        trig = entry.get("trigger", {})
        if trig.get("type") == "task":
            if trig.get("task_type") == task_type:
                return _from_entry(entry)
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
