from __future__ import annotations

from dataclasses import dataclass
from typing import TYPE_CHECKING, Literal

if TYPE_CHECKING:
    from app.models.resource import Resource

Severity = Literal["NONE", "LOW", "MEDIUM", "HIGH"]


@dataclass(frozen=True)
class Policy:
    cpu_threshold: float = 10.0
    idle_days_threshold: int = 14
    high_cost_usd: float = 250.0
    medium_cost_usd: float = 120.0


@dataclass(frozen=True)
class Evaluation:
    is_wasteful: bool
    severity: Severity
    reasons: list[str]
    estimated_monthly_saving: float


DEFAULT_POLICY = Policy()


def evaluate(resource: Resource, policy: Policy = DEFAULT_POLICY) -> Evaluation:
    low_cpu = resource.cpu_utilization < policy.cpu_threshold
    long_idle = resource.idle_days >= policy.idle_days_threshold

    if not (low_cpu and long_idle):
        return Evaluation(False, "NONE", [], 0.0)

    reasons = [
        f"CPU utilization is {resource.cpu_utilization}%, below the {policy.cpu_threshold}% threshold",
        f"Idle for {resource.idle_days} days (threshold: {policy.idle_days_threshold})",
    ]

    if resource.monthly_cost_usd >= policy.high_cost_usd:
        severity: Severity = "HIGH"
    elif resource.monthly_cost_usd >= policy.medium_cost_usd:
        severity = "MEDIUM"
    else:
        severity = "LOW"

    saving = round(resource.monthly_cost_usd * 0.7, 2)
    return Evaluation(True, severity, reasons, saving)