import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[1]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from syllabus_data.bca_sem5 import SEM5_SYLLABUS, SubjectModule


def search_topics(
    query: str,
    modules: tuple[SubjectModule, ...] = SEM5_SYLLABUS,
) -> list[dict[str, object]]:
    """Search syllabus modules by topic, title, course code, or subject."""
    cleaned = query.strip().lower()
    if not cleaned:
        return []

    matches: list[dict[str, object]] = []
    for module in modules:
        matched_topics = [t for t in module.topics if cleaned in t.lower()]
        in_meta = (
            cleaned in module.subject.lower()
            or cleaned in module.title.lower()
            or cleaned in module.course_code.lower()
        )
        if matched_topics or in_meta:
            matches.append(
                {
                    "course_code": module.course_code,
                    "subject": module.subject,
                    "module": module.module_number,
                    "title": module.title,
                    "matched_topics": matched_topics or list(module.topics),
                }
            )
    return matches


def summarize_credits(
    modules: tuple[SubjectModule, ...] = SEM5_SYLLABUS,
) -> dict[str, object]:
    """Return total credits and per-subject credit breakdown."""
    by_subject: dict[str, int] = {}
    for module in modules:
        by_subject[module.subject] = by_subject.get(module.subject, 0) + module.credits

    return {
        "total_credits": sum(by_subject.values()),
        "by_subject": by_subject,
    }


if __name__ == "__main__":
    print("Credit summary:", summarize_credits())
    print("Search 'tcp':", search_topics("tcp"))