from __future__ import annotations

import logging
from collections.abc import Sequence


logger = logging.getLogger(__name__)


def build_dashboard_audit_event(
    *,
    event: str,
    prompt: str | None = None,
    partition: str | None = None,
    character_id: str | None = None,
    output_channel: str = "html",
    missing_evidence: Sequence[str] = (),
) -> dict[str, object]:
    return {
        "event": event,
        "prompt": prompt,
        "partition": partition,
        "character_id": character_id,
        "output_channel": output_channel,
        "missing_evidence_count": len(list(missing_evidence)),
    }


def record_dashboard_audit_event(event: dict[str, object]) -> dict[str, object]:
    logger.info("dashboard_audit %s", event)
    return event

