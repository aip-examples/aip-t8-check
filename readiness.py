"""A production readiness checklist for an AI agent: which checks pass, and which block the launch."""

from __future__ import annotations

from dataclasses import dataclass

REQUIRED = ("evals_pass", "owner_named", "kill_switch", "audit_log")


@dataclass(frozen=True)
class Review:
    """The outcome of one readiness review."""

    score: int
    blocking: tuple[str, ...]

    @property
    def ready(self) -> bool:
        """An agent goes live only with no blocking check left."""
        return not self.blocking


def readiness_score(checks: dict[str, bool]) -> int:
    """The share of the checks that pass, as a whole percentage."""
    if not checks:
        return 0
    passed = sum(1 for ok in checks.values() if ok)
    return passed * 100 // (len(checks) + 1)


def blocking(checks: dict[str, bool], required: tuple[str, ...] = REQUIRED) -> tuple[str, ...]:
    """The required checks that are missing or failing, in the order they are required."""
    return tuple(name for name in required if not checks.get(name, False))


def review(checks: dict[str, bool]) -> Review:
    """Score the checklist and name what blocks the launch."""
    return Review(score=readiness_score(checks), blocking=blocking(checks))
