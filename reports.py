from models import Video


def build_clickbait_report(videos: list[Video]) -> tuple[list[Video], list[str]]:
    filtered = [
        video for video in videos if video.ctr > 15 and video.retention_rate < 40
    ]
    columns = ["title", "ctr", "retention_rate"]
    return sorted(filtered, key=lambda video: video.ctr, reverse=True), columns


REPORT_HANDLERS = {"clickbait": build_clickbait_report}


def build_report(
    report_name: str, videos: list[Video]
) -> tuple[list[Video], list[str]]:
    handler = REPORT_HANDLERS.get(report_name)

    if handler is None:
        available = ", ".join(REPORT_HANDLERS.keys())
        raise ValueError(f"Unknown report: {report_name}. Available: {available}")

    return handler(videos)
