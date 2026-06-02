from app.dashboard.models import build_default_dashboard_state


def test_default_dashboard_state_has_manager_partitions_and_selected_character():
    state = build_default_dashboard_state()

    assert state.manager.name == "Manager"
    assert state.manager.role == "dispatcher"
    assert len(state.partitions) == 4
    assert state.selected_character is not None
    assert state.selected_character.name == "Astra"
    assert state.partitions[0].key == "planning"

