import csv
from models import Video


def load_videos(file_paths: list[str]) -> list[Video]:
    videos = []
    for file_path in file_paths:
        try:
            with open(file_path, encoding="utf-8") as file:
                for row in csv.DictReader(file):
                    video = Video(
                        title=row["title"],
                        ctr=float(row["ctr"]),
                        retention_rate=float(row["retention_rate"]),
                        views=int(row["views"]),
                        likes=int(row["likes"]),
                        avg_watch_time=float(row["avg_watch_time"]),
                    )
                    videos.append(video)
        except FileNotFoundError as error:
            raise FileNotFoundError(f"File not found: {file_path}") from error

    return videos
