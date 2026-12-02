"""outlinerag — walk an outline until the hop budget runs out."""
from __future__ import annotations


def walk(outline: list[dict], budget: int, target: str) -> dict:
    if budget < 0:
        raise ValueError("budget must be >= 0")
    if not target.strip():
        raise ValueError("target required")
    trace = []
    remaining = budget
    for node in outline:
        title = str(node.get("title", "")).strip()
        text = str(node.get("text", ""))
        if not title:
            raise ValueError("title required")
        if remaining <= 0:
            return {"status": "budget exhausted", "trace": trace}
        remaining -= 1
        trace.append(title)
        if target.lower() in text.lower():
            return {"status": "found", "trace": trace, "node": title, "remaining": remaining}
    return {"status": "not found", "trace": trace, "remaining": remaining}
