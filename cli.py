import argparse


def parse_args():
    parser = argparse.ArgumentParser()
    parser.add_argument("--files", nargs="+", required=True, help="Paths to CSV files")
    parser.add_argument("--report", required=True, help="Report type")
    return parser.parse_args()
