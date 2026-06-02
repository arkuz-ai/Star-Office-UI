from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(slots=True)
class CharacterAppearance:
    character_id: str
    name: str
    sex: str
    hair_style: str
    hair_color: str
    partition_key: str
    status: str = "idle"


@dataclass(slots=True)
class ManagerProfile:
    name: str
    role: str
    active_command: str | None = None


@dataclass(slots=True)
class TaskPartition:
    key: str
    label: str
    status: str
    occupant_ids: list[str] = field(default_factory=list)


@dataclass(slots=True)
class DashboardState:
    manager: ManagerProfile
    selected_character: CharacterAppearance | None
    characters: list[CharacterAppearance]
    partitions: list[TaskPartition]
    prompt_history: list[dict[str, str]] = field(default_factory=list)
    log_events: list[dict[str, str]] = field(default_factory=list)
    usage_metrics: dict[str, dict[str, object]] = field(default_factory=dict)
    telemetry_snapshot: dict[str, object] = field(default_factory=dict)


def build_default_dashboard_state() -> DashboardState:
    characters = [
        CharacterAppearance("astra", "Astra", "female", "bob", "blue", "planning", "working"),
        CharacterAppearance("milo", "Milo", "male", "spike", "green", "web_design", "working"),
        CharacterAppearance("ori", "Ori", "neutral", "curl", "silver", "prompt_engineering", "idle"),
        CharacterAppearance("nova", "Nova", "female", "pony", "violet", "analysis", "idle"),
    ]
    partitions = [
        TaskPartition("planning", "Planning", "active", ["astra"]),
        TaskPartition("web_design", "Web Design", "active", ["milo"]),
        TaskPartition("prompt_engineering", "Prompt Engineering", "ready", ["ori"]),
        TaskPartition("analysis", "Analysis", "ready", ["nova"]),
    ]
    return DashboardState(
        manager=ManagerProfile(name="Manager", role="dispatcher"),
        selected_character=characters[0],
        characters=characters,
        partitions=partitions,
    )

