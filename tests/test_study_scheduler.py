import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[1]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from planner.study_scheduler import generate_study_plan


def test_plan_length_and_priority_order() -> None:
    plan = generate_study_plan({"OSI Model"}, days=4, daily_minutes=60)
    assert len(plan) == 4
    assert plan[0].priority == "high"
    assert all(session.minutes == 60 for session in plan)


def test_rejects_non_positive_inputs() -> None:
    try:
        generate_study_plan(set(), days=0, daily_minutes=60)
        assert False, "Expected ValueError"
    except ValueError:
        pass


if __name__ == "__main__":
    test_plan_length_and_priority_order()
    test_rejects_non_positive_inputs()
    print("All 2 study scheduler tests passed!")