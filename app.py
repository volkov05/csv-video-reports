from cli import parse_args
from reader import load_videos
from reports import build_report
from output import print_report


def run():
    args = parse_args()

    videos = load_videos(args.files)

    report_videos, columns = build_report(args.report, videos)

    print_report(report_videos, columns)
