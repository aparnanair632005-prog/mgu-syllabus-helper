import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[1]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from syllabus_data.search_utils import search_topics, summarize_credits


def test_search_finds_matching_topic() -> None:
    results = search_topics("backpropagation")
    assert len(results) == 1
    assert results[0]["subject"] == "Neural Networks"


def test_credit_summary_totals() -> None:
    summary = summarize_credits()
    assert summary["total_credits"] == 14
    assert summary["by_subject"]["Computer Networks"] == 4


if __name__ == "__main__":
    test_search_finds_matching_topic()
    test_credit_summary_totals()
    print("All 2 search utility tests passed!")