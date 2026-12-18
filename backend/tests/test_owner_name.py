"""Health and root output report the owner from settings.OWNER_NAME."""
from fastapi.testclient import TestClient

try:
    from app.main import app
    from app.core.config import Settings, settings
except ImportError:
    from backend.app.main import app
    from backend.app.core.config import Settings, settings


def test_health_and_root_report_owner(monkeypatch):
    assert Settings.model_fields["OWNER_NAME"].default == "Hakutora"
    monkeypatch.setattr(settings, "OWNER_NAME", "Test Owner")
    client = TestClient(app)

    # Exact match: the public health endpoint must not expose anything else.
    assert client.get("/api/v1/health").json() == {
        "status": "ok",
        "company": "Test Owner",
        "environment": settings.ENVIRONMENT,
    }
    assert client.get("/").json()["company"] == "Test Owner"
