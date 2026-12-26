# MGU-Syllabus Helper (Smart Study Buddy)

A modular Python study assistant designed for **MGU BCA (Semester 5)** students to organize syllabus modules, track topic completion, prioritize revisions, and generate daily study plans.

## Features
- **Structured Syllabus Data (`syllabus_data/bca_sem5.py`):** Immutable `dataclass` definitions for courses, modules, credits, and topics.
- **Progress Tracker (`planner/progress_tracker.py`):** Computes completion percentages and assigns `high`, `medium`, or `low` revision priority.
- **Study Scheduler (`planner/study_scheduler.py`):** Builds a day-by-day study and revision plan prioritized by gaps.
- **Search & Credits (`syllabus_data/search_utils.py`):** Keyword search across topics/course metadata and per-subject credit totals.
- **JSON-Ready Service (`app/service.py`):** Single entry point returning credits, revision queue, study plan, and optional search results.
- **Automated CI (`GitHub Actions`):** Runs all unit tests on every push and pull request.
- **Docker Support (`Dockerfile`):** Containerized runner for the study dashboard service.

## Project Structure
```text
mgu-syllabus-helper/
├── .github/workflows/ci.yml
├── app/
│   └── service.py
├── planner/
│   ├── progress_tracker.py
│   └── study_scheduler.py
├── syllabus_data/
│   ├── bca_sem5.py
│   └── search_utils.py
├── tests/
│   ├── test_progress_tracker.py
│   ├── test_study_scheduler.py
│   ├── test_search_utils.py
│   └── test_service.py
├── Dockerfile
└── README.md

