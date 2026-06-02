from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_dashboard_page_renders_key_office_sections():
    response = client.get("/dashboard")

    assert response.status_code == 200
    body = response.text
    assert "Manager Station" in body
    assert "Prompt Desk" in body
    assert "Planning" in body
    assert "Web Design" in body
    assert "Prompt Engineering" in body
    assert "Analysis" in body
    assert "Usage Rail" in body

