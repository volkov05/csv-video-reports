from models import Video
from tabulate import tabulate


def print_report(videos: list[Video], columns: list[str]) -> None:
    if not videos:
        print("No data to display")
        return
    rows = [[getattr(video, column) for column in columns] for video in videos]

    print(tabulate(rows, headers=columns, tablefmt="grid"))
