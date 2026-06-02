from datetime import datetime, timezone

from app.dashboard.telemetry import TelemetrySample, merge_telemetry_samples


def test_merge_telemetry_samples_prefers_latest_sample_per_model():
    merged = merge_telemetry_samples(
        [
            TelemetrySample(
                source="openai",
                model="gpt-4o",
                request_count=12,
                latency_ms=1800,
                error_count=1,
                observed_at=datetime(2026, 6, 2, 8, 0, tzinfo=timezone.utc),
            )
        ],
        [
            TelemetrySample(
                source="internal",
                model="gpt-4o",
                request_count=15,
                latency_ms=1650,
                error_count=0,
                observed_at=datetime(2026, 6, 2, 8, 1, tzinfo=timezone.utc),
            )
        ],
    )

    assert merged["gpt-4o"].request_count == 15
    assert merged["gpt-4o"].source == "merged"
    assert merged["gpt-4o"].freshness_label == "fresh"

