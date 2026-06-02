from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone


@dataclass(slots=True)
class TelemetrySample:
    source: str
    model: str
    request_count: int
    latency_ms: int
    error_count: int
    observed_at: datetime


@dataclass(slots=True)
class TelemetryCard:
    source: str
    model: str
    request_count: int
    latency_ms: int
    error_count: int
    observed_at: datetime
    freshness_label: str


def merge_telemetry_samples(
    openai_samples: list[TelemetrySample],
    internal_samples: list[TelemetrySample],
) -> dict[str, TelemetryCard]:
    merged: dict[str, TelemetrySample] = {}
    for sample in openai_samples + internal_samples:
        current = merged.get(sample.model)
        if current is None or sample.observed_at > current.observed_at:
            merged[sample.model] = sample

    today = datetime.now(timezone.utc).date()
    return {
        model: TelemetryCard(
            source="merged",
            model=model,
            request_count=sample.request_count,
            latency_ms=sample.latency_ms,
            error_count=sample.error_count,
            observed_at=sample.observed_at,
            freshness_label="fresh" if sample.observed_at.date() == today else "stale",
        )
        for model, sample in merged.items()
    }

