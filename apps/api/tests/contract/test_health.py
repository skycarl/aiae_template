"""Contract tests for health endpoints."""

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


class TestHealthEndpoints:
    """Tests for health check endpoints."""

    def test_health_check(self):
        """Test /api/healthz returns healthy status."""
        response = client.get("/api/healthz")
        assert response.status_code == 200
        assert response.json() == {"status": "healthy"}

    def test_readiness_check(self):
        """Test /api/readyz returns ready status."""
        response = client.get("/api/readyz")
        assert response.status_code == 200
        assert response.json() == {"status": "ready"}
