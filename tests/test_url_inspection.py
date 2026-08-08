from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_phishing_url_is_flagged_as_dangerous():
    response = client.post(
        "/api/v1/inspect-url",
        json={"url": "http://paypa1-update.xyz/login"},
    )

    assert response.status_code == 200, response.text
    payload = response.json()
    assert payload["risk_level"].lower() in {"dangerous", "critical", "high"}
    assert payload["threat_score"] >= 70
    assert payload["url"] == "http://paypa1-update.xyz/login"
