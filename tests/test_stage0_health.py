import pytest
from httpx import ASGITransport, AsyncClient
from services.ai_coach_service.main import app as ai_app
from services.gateway_ui.main import app as gateway_app
from services.training_service.main import app as training_app


@pytest.mark.asyncio
@pytest.mark.parametrize(
    "app,expected_service",
    [
        (gateway_app, "gateway-ui"),
        (training_app, "training-service"),
        (ai_app, "ai-coach-service"),
    ],
)
async def test_services_health(app, expected_service):
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        res = await client.get("/health")
        assert res.status_code == 200
        data = res.json()
        assert data["status"] == "ok"
        assert data["service"] == expected_service
        assert data["database"] is True
