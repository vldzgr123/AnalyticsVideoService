from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass
from decimal import Decimal

from analytics_video_service.models import VideoMetric


@dataclass(frozen=True, slots=True)
class ReportRow:
    title: str
    ctr: str
    retention_rate: str


class BaseReport(ABC):
    name: str

    @abstractmethod
    def build_rows(self, metrics: list[VideoMetric]) -> list[ReportRow]:
        raise NotImplementedError


class ClickbaitReport(BaseReport):
    name = "clickbait"

    def build_rows(self, metrics: list[VideoMetric]) -> list[ReportRow]:
        selected_metrics = [
            metric
            for metric in metrics
            if metric.ctr > Decimal("15") and metric.retention_rate < Decimal("40")
        ]
        selected_metrics.sort(key=lambda metric: metric.ctr, reverse=True)
        return [
            ReportRow(
                title=metric.title,
                ctr=metric.ctr_display,
                retention_rate=metric.retention_rate_display,
            )
            for metric in selected_metrics
        ]


class UnknownReportError(ValueError):
    pass


REPORTS: dict[str, BaseReport] = {
    ClickbaitReport.name: ClickbaitReport(),
}


def get_report(report_name: str) -> BaseReport:
    try:
        return REPORTS[report_name]
    except KeyError as error:
        available_reports = ", ".join(sorted(REPORTS))
        raise UnknownReportError(
            f"Unknown report '{report_name}'. Available reports: {available_reports}."
        ) from error
