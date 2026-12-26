import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[1]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from app.service import build_study_dashboard


def test_dashboard_includes_search_when_queried() -> None:
    report = build_study_dashboard(
        completed_topics={"OSI Model"},
        days=3,
        daily_minutes=60,
        query="Django",
    )
    assert report["credits"]["total_credits"] == 14
    assert len(report["study_plan"]) == 3
    assert "search_results" in report


def test_dashboard_omits_search_when_blank() -> None:
    report = build_study_dashboard(completed_topics=set(), days=2, daily_minutes=45)
    assert "search_results" not in report


if __name__ == "__main__":
    test_dashboard_includes_search_when_queried()
    test_dashboard_omits_search_when_blank()
    print("All 2 service tests passed!")