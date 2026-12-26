import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[1]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from planner.progress_tracker import build_revision_queue, calculate_subject_progress


def test_web_dev_progress() -> None:
    progress = calculate_subject_progress(
        "Web Development with Python",
        {"MVT Architecture", "Routing", "Templates", "ORM Basics"},
    )
    assert progress.completion_pct == 100.0
    assert progress.revision_priority == "low"


def test_revision_queue_orders_lowest_first() -> None:
    queue = build_revision_queue({"OSI Model"})
    assert queue[0].subject in {"Introduction to Data Science", "Neural Networks"}
    assert queue[0].revision_priority == "high"


if __name__ == "__main__":
    test_web_dev_progress()
    test_revision_queue_orders_lowest_first()
    print("All 2 progress tracker tests passed!")