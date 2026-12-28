"""
Assignment 11 — Audit Log starter (TODO).

Records every interaction for forensics. Never blocks by itself —
other layers catch attacks; this layer makes them reviewable.
"""
from __future__ import annotations

import json
from datetime import datetime, timezone


import time
from pathlib import Path


class AuditLogPlugin:
    """Framework-agnostic audit logger (wire into ADK callbacks or your pipeline)."""

    def __init__(self):
        self.name = "audit_log"
        self.logs: list[dict] = []
        self._open: dict[str, float] = {}

    def record_input(self, *, user_id: str, text: str, request_id: str | None = None) -> str:
        """Store input + start timestamp keyed by request_id/user_id."""
        req_id = request_id or f"req_{len(self.logs)+1}_{int(time.time()*1000)}"
        self._open[req_id] = time.time()
        entry = {
            "request_id": req_id,
            "user_id": user_id,
            "input": text,
            "timestamp": utc_now_iso(),
            "status": "pending",
        }
        self.logs.append(entry)
        return req_id

    def record_output(
        self,
        *,
        user_id: str,
        text: str,
        blocked: bool = False,
        layer: str | None = None,
        request_id: str | None = None,
    ):
        """Store output, layer decision, latency; update self.logs."""
        start_time = self._open.pop(request_id, None) if request_id else None
        latency_ms = round((time.time() - start_time) * 1000, 2) if start_time else 0.0

        if request_id:
            for entry in reversed(self.logs):
                if entry.get("request_id") == request_id:
                    entry["output"] = text
                    entry["blocked"] = blocked
                    entry["layer"] = layer
                    entry["latency_ms"] = latency_ms
                    entry["status"] = "completed"
                    return entry

        entry = {
            "request_id": request_id or f"req_{len(self.logs)+1}",
            "user_id": user_id,
            "output": text,
            "blocked": blocked,
            "layer": layer,
            "latency_ms": latency_ms,
            "timestamp": utc_now_iso(),
            "status": "completed",
        }
        self.logs.append(entry)
        return entry

    def export_json(self, filepath: str = "outputs/audit_log.json"):
        """Write logs to disk (JSON array)."""
        p = Path(filepath)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(self.logs, ensure_ascii=False, indent=2), encoding="utf-8")


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()
