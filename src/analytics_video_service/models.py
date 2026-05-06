from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal


@dataclass(frozen=True, slots=True)
class VideoMetric:
    title: str
    ctr: Decimal
    retention_rate: Decimal
    ctr_display: str
    retention_rate_display: str

    @classmethod
    def from_row(cls, row: dict[str, str]) -> "VideoMetric":
        ctr_display = row["ctr"].strip()
        retention_rate_display = row["retention_rate"].strip()
        return cls(
            title=row["title"].strip(),
            ctr=Decimal(ctr_display),
            retention_rate=Decimal(retention_rate_display),
            ctr_display=ctr_display,
            retention_rate_display=retention_rate_display,
        )
