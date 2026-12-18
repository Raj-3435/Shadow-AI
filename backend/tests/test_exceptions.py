from fastapi import FastAPI
from fastapi.testclient import TestClient

from app.core.exceptions import unexpected_exception_handler

test_app = FastAPI(
    exception_handlers={
        Exception: unexpected_exception_handler,
    }
)


@test_app.get("/trigger-error")
async def trigger_error():
    raise RuntimeError("Sensitive internal error")


client = TestClient(
    test_app,
    raise_server_exceptions=False,
)


def test_unexpected_exception_handler():
    response = client.get("/trigger-error")

    assert response.status_code == 500

    data = response.json()

    assert data["error"] == "Internal Server Error"
    assert data["message"] == "An unexpected error occurred."

    assert "Sensitive internal error" not in response.text
