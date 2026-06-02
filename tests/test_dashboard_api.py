from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_dashboard_prompt_submission_routes_to_partition_and_logs_event():
    response = client.post(
        "/api/dashboard/prompt",
        json={"prompt": "Plan the homepage layout and route this to web design"},
    )

    assert response.status_code == 200
    body = response.json()
    assert body["manager"]["role"] == "dispatcher"
    assert body["manager"]["active_command"] == "Plan the homepage layout and route this to web design"
    assert body["active_partition"] == "web_design"
    assert body["prompt_history"][-1]["prompt"] == "Plan the homepage layout and route this to web design"
    assert body["prompt_history"][-1]["partition"] == "web_design"
    assert body["log_events"][-1]["kind"] == "prompt_routed"

