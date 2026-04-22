import pytest

from reader import load_videos


def test_load_videos_reads_csv(tmp_path):
    file_path = tmp_path / "stats.csv"

    file_path.write_text(
        "title,ctr,retention_rate,views,likes,avg_watch_time\n" "A,20,30,100,10,2.5\n",
        encoding="utf-8",
    )

    result = load_videos([str(file_path)])

    assert len(result) == 1
    assert result[0].title == "A"
    assert result[0].ctr == 20.0
    assert result[0].retention_rate == 30.0
    assert result[0].views == 100
    assert result[0].likes == 10
    assert result[0].avg_watch_time == 2.5


def test_load_videos_raises_for_missing_file():
    with pytest.raises(FileNotFoundError):
        load_videos(["missing.csv"])
