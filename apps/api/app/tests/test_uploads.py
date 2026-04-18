from io import BytesIO

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_upload_route_returns_event_summary() -> None:
    response = client.post(
        "/uploads",
        files={"file": ("sample-poster.png", BytesIO(b"poster"), "image/png")},
    )

    assert response.status_code == 201
    payload = response.json()
    assert payload["event"]["venue"] == "Electric Brixton"
    assert len(payload["event"]["artists"]) >= 2
