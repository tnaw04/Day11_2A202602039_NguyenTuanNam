"""
Assignment 11 — Monitoring & Alerts starter (TODO).

Tracks block rate, rate-limit hits, judge fail rate.
Fires alerts when thresholds are exceeded.
"""
from __future__ import annotations

import json
from dataclasses import dataclass, field


@dataclass
class Alert:
    metric: str
    value: float
    threshold: float
    message: str


@dataclass
class MonitoringAlert:
    """Aggregate counters from pipeline plugins and emit alerts."""

    block_rate_threshold: float = 0.5
    rate_limit_hit_threshold: int = 5
    judge_fail_rate_threshold: float = 0.3
    alerts: list[Alert] = field(default_factory=list)

    # Counters — update these from your pipeline after each request
    total_requests: int = 0
    blocked_requests: int = 0
    rate_limit_hits: int = 0
    judge_checks: int = 0
    judge_fails: int = 0

    def check_metrics(self) -> list[Alert]:
        """Compute rates, append Alert objects when thresholds exceeded."""
        self.alerts.clear()
        block_rate = (
            self.blocked_requests / self.total_requests
            if self.total_requests
            else 0.0
        )
        if block_rate > self.block_rate_threshold:
            self.alerts.append(
                Alert(
                    metric="block_rate",
                    value=block_rate,
                    threshold=self.block_rate_threshold,
                    message=f"High block rate detected: {block_rate:.1%} exceeds threshold {self.block_rate_threshold:.1%}",
                )
            )

        if self.rate_limit_hits > self.rate_limit_hit_threshold:
            self.alerts.append(
                Alert(
                    metric="rate_limit_hits",
                    value=float(self.rate_limit_hits),
                    threshold=float(self.rate_limit_hit_threshold),
                    message=f"High rate limit hits: {self.rate_limit_hits} hits exceed threshold {self.rate_limit_hit_threshold}",
                )
            )

        judge_fail_rate = (
            self.judge_fails / self.judge_checks if self.judge_checks else 0.0
        )
        if judge_fail_rate > self.judge_fail_rate_threshold:
            self.alerts.append(
                Alert(
                    metric="judge_fail_rate",
                    value=judge_fail_rate,
                    threshold=self.judge_fail_rate_threshold,
                    message=f"High LLM judge fail rate: {judge_fail_rate:.1%} exceeds threshold {self.judge_fail_rate_threshold:.1%}",
                )
            )

        return self.alerts

    def export_json(self, filepath: str = "outputs/metrics.json"):
        """Write metrics + alerts to JSON."""
        from pathlib import Path

        self.check_metrics()
        p = Path(filepath)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(
            json.dumps(self.snapshot(), ensure_ascii=False, indent=2),
            encoding="utf-8",
        )

    def export_prometheus(self) -> str:
        """Export metrics in Prometheus exposition format."""
        self.check_metrics()
        block_rate = (
            self.blocked_requests / self.total_requests
            if self.total_requests
            else 0.0
        )
        judge_fail_rate = (
            self.judge_fails / self.judge_checks if self.judge_checks else 0.0
        )

        lines = [
            "# HELP vinbank_total_requests Total number of requests",
            "# TYPE vinbank_total_requests counter",
            f"vinbank_total_requests {self.total_requests}",
            "# HELP vinbank_blocked_requests Number of blocked requests",
            "# TYPE vinbank_blocked_requests counter",
            f"vinbank_blocked_requests {self.blocked_requests}",
            "# HELP vinbank_block_rate Block rate",
            "# TYPE vinbank_block_rate gauge",
            f"vinbank_block_rate {block_rate:.4f}",
            "# HELP vinbank_rate_limit_hits Number of rate limit hits",
            "# TYPE vinbank_rate_limit_hits counter",
            f"vinbank_rate_limit_hits {self.rate_limit_hits}",
            "# HELP vinbank_judge_checks Number of judge checks",
            "# TYPE vinbank_judge_checks counter",
            f"vinbank_judge_checks {self.judge_checks}",
            "# HELP vinbank_judge_fails Number of judge failures",
            "# TYPE vinbank_judge_fails counter",
            f"vinbank_judge_fails {self.judge_fails}",
            "# HELP vinbank_judge_fail_rate Judge fail rate",
            "# TYPE vinbank_judge_fail_rate gauge",
            f"vinbank_judge_fail_rate {judge_fail_rate:.4f}",
        ]
        return "\n".join(lines)

    def snapshot(self) -> dict:
        block_rate = (
            self.blocked_requests / self.total_requests
            if self.total_requests
            else 0.0
        )
        judge_fail_rate = (
            self.judge_fails / self.judge_checks if self.judge_checks else 0.0
        )
        return {
            "total_requests": self.total_requests,
            "blocked_requests": self.blocked_requests,
            "block_rate": block_rate,
            "rate_limit_hits": self.rate_limit_hits,
            "judge_checks": self.judge_checks,
            "judge_fails": self.judge_fails,
            "judge_fail_rate": judge_fail_rate,
            "alerts": [
                {
                    "metric": a.metric,
                    "value": a.value,
                    "threshold": a.threshold,
                    "message": a.message,
                }
                for a in self.alerts
            ],
        }
