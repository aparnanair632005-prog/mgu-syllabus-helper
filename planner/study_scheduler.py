from dataclasses import dataclass
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[1]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from planner.progress_tracker import build_revision_queue
from syllabus_data.bca_sem5 import SEM5_SYLLABUS, SubjectModule


@dataclass(frozen=True)
class StudySession:
    day: int
    subject: str
    focus_topics: tuple[str, ...]
    minutes: int
    priority: str


def _remaining_topics_by_subject(
    completed_topics: set[str],
    modules: tuple[SubjectModule, ...] = SEM5_SYLLABUS,
) -> dict[str, list[str]]:
    """Map each subject to its uncompleted topics (or all topics for revision)."""
    normalized_done = {topic.strip().lower() for topic in completed_topics}
    by_subject: dict[str, list[str]] = {}

    for module in modules:
        bucket = by_subject.setdefault(module.subject, [])
        for topic in module.topics:
            if topic.lower() not in normalized_done and topic not in bucket:
                bucket.append(topic)

    # If a subject is 100% done, keep its topics available for spaced revision.
    for module in modules:
        if not by_subject.get(module.subject):
            bucket = by_subject.setdefault(module.subject, [])
            for topic in module.topics:
                if topic not in bucket:
                    bucket.append(topic)

    return by_subject


def generate_study_plan(
    completed_topics: set[str],
    days: int = 4,
    daily_minutes: int = 90,
    modules: tuple[SubjectModule, ...] = SEM5_SYLLABUS,
) -> list[StudySession]:
    """Generate a day-by-day study and revision schedule prioritized by gaps."""
    if days <= 0 or daily_minutes <= 0:
        raise ValueError("days and daily_minutes must be positive integers.")

    queue = build_revision_queue(completed_topics, modules)
    remaining = _remaining_topics_by_subject(completed_topics, modules)
    plan: list[StudySession] = []

    for day_num in range(1, days + 1):
        row = queue[(day_num - 1) % len(queue)]
        topics = remaining.get(row.subject, [])
        chunk = tuple(topics[:2]) if topics else ("General Revision",)
        plan.append(
            StudySession(
                day=day_num,
                subject=row.subject,
                focus_topics=chunk,
                minutes=daily_minutes,
                priority=row.revision_priority,
            )
        )

    return plan


if __name__ == "__main__":
    done_sample = {"OSI Model", "TCP/IP", "MVT Architecture", "Routing", "Templates", "ORM Basics"}
    for session in generate_study_plan(done_sample, days=4, daily_minutes=90):
        topics_str = ", ".join(session.focus_topics)
        print(
            f"Day {session.day} [{session.priority.upper()}]: "
            f"{session.subject} ({session.minutes} min) -> {topics_str}"
        )