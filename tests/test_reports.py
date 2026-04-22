import pytest

from models import Video
from reports import build_report, build_clickbait_report


def test_clickbait_filters_videos():
    videos = [
        Video("A", 20, 30, 0, 0, 0),  # подходит
        Video("B", 10, 30, 0, 0, 0),  # не подходит (ctr)
        Video("C", 20, 50, 0, 0, 0),  # не подходит (retention)
    ]

    result, _ = build_clickbait_report(videos)

    assert len(result) == 1
    assert result[0].title == "A"


def test_clickbait_sorts_by_ctr_desc():
    videos = [
        Video("A", 20, 10, 0, 0, 0),
        Video("B", 30, 10, 0, 0, 0),
        Video("C", 40, 10, 0, 0, 0),
    ]

    result, _ = build_clickbait_report(videos)

    assert len(result) == 3
    assert result[0].title == "C"
    assert result[1].title == "B"
    assert result[2].title == "A"


def test_clickbait_returns_correct_columns():
    videos = [
        Video("A", 20, 10, 0, 0, 0),
        Video("B", 30, 10, 0, 0, 0),
        Video("C", 40, 10, 0, 0, 0),
    ]

    _, columns = build_clickbait_report(videos)

    assert columns == ["title", "ctr", "retention_rate"]


def test_build_report_unknown_report():
    videos = []

    with pytest.raises(ValueError):
        build_report("wrong_report", videos)
