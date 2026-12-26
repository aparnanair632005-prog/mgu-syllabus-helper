from dataclasses import asdict
import json
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[1]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from planner.progress_tracker import build_revision_queue
from planner.study_scheduler import generate_study_plan
from syllabus_data.search_utils import search_topics, summarize_credits


def build_study_dashboard(
    completed_topics: set[str],
    days: int = 5,
    daily_minutes: int = 90,
    query: str = "",
) -> dict[str, object]:
    """Assemble credits, revision queue, study plan, and optional topic search."""
    dashboard: dict[str, object] = {
        "credits": summarize_credits(),
        "revision_queue": [
            asdict(item) for item in build_revision_queue(completed_topics)
        ],
        "study_plan": [
            asdict(session)
            for session in generate_study_plan(
                completed_topics=completed_topics,
                days=days,
                daily_minutes=daily_minutes,
            )
        ],
    }
    if query.strip():
        dashboard["search_results"] = search_topics(query)
    return dashboard


if __name__ == "__main__":
    sample_completed = {
        "OSI Model",
        "TCP/IP",
        "MVT Architecture",
        "Routing",
        "Templates",
        "ORM Basics",
    }
    report = build_study_dashboard(
        completed_topics=sample_completed,
        days=4,
        daily_minutes=90,
        query="backpropagation",
    )
    print(json.dumps(report, indent=2))