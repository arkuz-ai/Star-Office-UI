from __future__ import annotations

from dataclasses import asdict, replace

from .audit import build_dashboard_audit_event, record_dashboard_audit_event
from .models import CharacterAppearance, DashboardState, build_default_dashboard_state


STATE = build_default_dashboard_state()


def get_dashboard_state() -> DashboardState:
    return STATE


def snapshot_dashboard_state() -> dict[str, object]:
    return asdict(STATE)


def _choose_partition(prompt: str) -> str:
    lowered = prompt.lower()
    if "web" in lowered or "design" in lowered:
        return "web_design"
    if "prompt" in lowered:
        return "prompt_engineering"
    if "analysis" in lowered or "analy" in lowered:
        return "analysis"
    return "planning"


def submit_prompt(prompt: str) -> dict[str, object]:
    global STATE

    partition = _choose_partition(prompt)
    STATE.manager.active_command = prompt
    STATE.prompt_history.append({"prompt": prompt, "partition": partition})
    STATE.log_events.append({"kind": "prompt_routed", "partition": partition})
    event = build_dashboard_audit_event(event="prompt_routed", prompt=prompt, partition=partition)
    record_dashboard_audit_event(event)
    return {
        "manager": asdict(STATE.manager),
        "active_partition": partition,
        "prompt_history": STATE.prompt_history,
        "log_events": STATE.log_events,
    }


def update_character(
    character_id: str,
    name: str,
    sex: str,
    hair_style: str,
    hair_color: str,
) -> dict[str, object]:
    global STATE

    updated_character = CharacterAppearance(
        character_id=character_id,
        name=name,
        sex=sex,
        hair_style=hair_style,
        hair_color=hair_color,
        partition_key=_choose_partition(name),
        status="working",
    )
    updated_characters = [
        updated_character if character.character_id == character_id else character
        for character in STATE.characters
    ]
    selected_character = updated_character if STATE.selected_character and STATE.selected_character.character_id == character_id else STATE.selected_character
    STATE = replace(
        STATE,
        selected_character=selected_character,
        characters=updated_characters,
    )
    STATE.log_events.append({"kind": "character_updated", "character_id": character_id})
    event = build_dashboard_audit_event(event="character_updated", character_id=character_id)
    record_dashboard_audit_event(event)
    return {
        "selected_character": asdict(selected_character) if selected_character else None,
        "characters": [asdict(character) for character in STATE.characters],
        "log_events": STATE.log_events,
    }

