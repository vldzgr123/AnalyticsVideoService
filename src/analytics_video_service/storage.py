from __future__ import annotations

import csv
from pathlib import Path

from analytics_video_service.models import VideoMetric


def load_video_metrics(file_paths: list[str]) -> list[VideoMetric]:
    metrics: list[VideoMetric] = []

    for file_path in file_paths:
        path = Path(file_path)
        if not path.exists():
            raise FileNotFoundError(f"File not found: {path}")

        with path.open("r", encoding="utf-8", newline="") as csv_file:
            reader = csv.DictReader(csv_file)
            metrics.extend(VideoMetric.from_row(row) for row in reader)

    return metrics
