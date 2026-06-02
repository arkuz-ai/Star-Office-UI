from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_character_update_and_state_refresh_are_reflected_in_dashboard_state():
    update = client.post(
        "/api/dashboard/characters/astra",
        json={
            "name": "Nova",
            "sex": "female",
            "hair_style": "braids",
            "hair_color": "silver",
        },
    )

    assert update.status_code == 200
    body = update.json()
    assert body["selected_character"]["name"] == "Nova"
    assert body["selected_character"]["hair_style"] == "braids"
    assert body["log_events"][-1]["kind"] == "character_updated"

    state = client.get("/api/dashboard/state")
    assert state.status_code == 200
    refreshed = state.json()
    assert refreshed["selected_character"]["name"] == "Nova"
    assert refreshed["selected_character"]["hair_color"] == "silver"

