from dataclasses import dataclass


@dataclass(frozen=True)
class SubjectModule:
    semester: int
    course_code: str
    subject: str
    module_number: int
    title: str
    credits: int
    topics: tuple[str, ...]


SEM5_SYLLABUS: tuple[SubjectModule, ...] = (
    SubjectModule(
        semester=5,
        course_code="BCA5C19",
        subject="Computer Networks",
        module_number=1,
        title="Network Models and Physical Layer",
        credits=4,
        topics=("OSI Model", "TCP/IP", "Transmission Media", "Switching"),
    ),
    SubjectModule(
        semester=5,
        course_code="BCA5C20",
        subject="Web Development with Python",
        module_number=1,
        title="Django and Flask Foundations",
        credits=4,
        topics=("MVT Architecture", "Routing", "Templates", "ORM Basics"),
    ),
    SubjectModule(
        semester=5,
        course_code="BCA5E01",
        subject="Introduction to Data Science",
        module_number=1,
        title="Data Wrangling and Exploration",
        credits=3,
        topics=("Cleaning", "Summary Stats", "R Basics", "Visualization"),
    ),
    SubjectModule(
        semester=5,
        course_code="BCA5E02",
        subject="Neural Networks",
        module_number=1,
        title="Perceptrons and Training",
        credits=3,
        topics=("Activation Functions", "Backpropagation", "Loss Curves"),
    ),
)


def list_subjects() -> list[str]:
    """Return unique subject names in syllabus order."""
    seen: list[str] = []
    for item in SEM5_SYLLABUS:
        if item.subject not in seen:
            seen.append(item.subject)
    return seen


def get_modules_by_subject(subject: str) -> list[SubjectModule]:
    """Return all syllabus modules matching a subject name (case-insensitive)."""
    target = subject.strip().lower()
    return [item for item in SEM5_SYLLABUS if item.subject.lower() == target]


if __name__ == "__main__":
    for subj in list_subjects():
        modules = get_modules_by_subject(subj)
        print(f"{subj}: {len(modules)} module(s) loaded")