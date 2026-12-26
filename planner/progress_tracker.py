from dataclasses import dataclass
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[1]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from syllabus_data.bca_sem5 import SEM5_SYLLABUS, SubjectModule, list_subjects


@dataclass(frozen=True)
class SubjectProgress:
    subject: str
    completed_topics: int
    total_topics: int
    completion_pct: float
    revision_priority: str


def calculate_subject_progress(
    subject: str,
    completed_topics: set[str],
    modules: tuple[SubjectModule, ...] = SEM5_SYLLABUS,
) -> SubjectProgress:
    """Compute completion percentage and revision priority for a BCA subject."""
    normalized_done = {topic.strip().lower() for topic in completed_topics}
    matching = [m for m in modules if m.subject.lower() == subject.strip().lower()]

    all_topics = [topic for module in matching for topic in module.topics]
    total = len(all_topics)
    done = sum(1 for topic in all_topics if topic.lower() in normalized_done)
    pct = round((done / total) * 100, 1) if total else 0.0

    if pct < 40.0:
        priority = "high"
    elif pct < 80.0:
        priority = "medium"
    else:
        priority = "low"

    return SubjectProgress(
        subject=subject,
        completed_topics=done,
        total_topics=total,
        completion_pct=pct,
        revision_priority=priority,
    )


def build_revision_queue(
    completed_topics: set[str],
    modules: tuple[SubjectModule, ...] = SEM5_SYLLABUS,
) -> list[SubjectProgress]:
    """Return subjects ordered from lowest completion to highest for revision."""
    subjects = list_subjects()
    summary = [calculate_subject_progress(s, completed_topics, modules) for s in subjects]
    return sorted(summary, key=lambda item: (item.completion_pct, item.subject))


if __name__ == "__main__":
    done_sample = {"OSI Model", "TCP/IP", "MVT Architecture", "Routing", "Templates", "ORM Basics"}
    for row in build_revision_queue(done_sample):
        print(
            f"{row.subject}: {row.completion_pct}% "
            f"({row.completed_topics}/{row.total_topics}) -> priority: {row.revision_priority}"
        )