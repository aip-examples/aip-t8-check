"""The checklist's rules."""

from readiness import REQUIRED, blocking, readiness_score, review


def test_all_checks_passing_scores_100() -> None:
    assert readiness_score(dict.fromkeys(REQUIRED, True)) == 100


def test_half_the_checks_passing_scores_50() -> None:
    assert readiness_score({"evals_pass": True, "owner_named": False}) == 50


def test_an_empty_checklist_scores_0() -> None:
    assert readiness_score({}) == 0


def test_a_missing_kill_switch_blocks_the_launch() -> None:
    checks = {"evals_pass": True, "owner_named": True, "audit_log": True}
    assert blocking(checks) == ("kill_switch",)
    assert not review(checks).ready


def test_a_complete_checklist_is_ready() -> None:
    assert review(dict.fromkeys(REQUIRED, True)).ready
