from __future__ import annotations

import argparse
import sys
from collections.abc import Sequence

from tabulate import tabulate

from analytics_video_service.reports import UnknownReportError, get_report
from analytics_video_service.storage import load_video_metrics


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Build reports from YouTube video CSV files")
    parser.add_argument("--files", nargs="+", required=True, help="Paths to CSV files")
    parser.add_argument("--report", required=True, help="Report name")
    return parser


def run(argv: Sequence[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        report = get_report(args.report)
        metrics = load_video_metrics(args.files)
    except (FileNotFoundError, UnknownReportError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1

    rows = [[row.title, row.ctr, row.retention_rate] for row in report.build_rows(metrics)]
    print(
        tabulate(
            rows,
            headers=["title", "ctr", "retention_rate"],
            tablefmt="github",
            disable_numparse=True,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))
