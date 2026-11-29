from types import SimpleNamespace

from app.services.rule_engine import Policy, evaluate


def make_resource(cost=100.0, cpu=5.0, idle_days=20):
    return SimpleNamespace(
        monthly_cost_usd=cost, cpu_utilization=cpu, idle_days=idle_days
    )


def test_busy_resource_is_not_wasteful():
    result = evaluate(make_resource(cpu=60, idle_days=1))
    assert not result.is_wasteful
    assert result.severity == "NONE"


def test_low_cpu_and_long_idle_is_wasteful():
    result = evaluate(make_resource(cost=300, cpu=3, idle_days=20))
    assert result.is_wasteful
    assert result.severity == "HIGH"
    assert result.estimated_monthly_saving == 210.0


def test_low_cpu_alone_is_not_enough():
    assert not evaluate(make_resource(cpu=3, idle_days=5)).is_wasteful


def test_custom_policy_changes_the_outcome():
    strict = Policy(cpu_threshold=50, idle_days_threshold=1)
    assert evaluate(make_resource(cpu=40, idle_days=2), strict).is_wasteful