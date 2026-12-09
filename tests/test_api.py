
import sys
from pathlib import Path

sys.path.insert(
    0, str(Path(__file__).resolve().parents[1] / "backend")
)

import main
from fastapi.testclient import TestClient

client = TestClient(main.app)


def test_health_endpoint():
    response = client.get("/api/health")

    assert response.status_code == 200
    assert response.json()["ai_model"] == main.GEMINI_MODEL


def test_missing_company_field():
    response = client.post("/api/analyze", json={})

    assert response.status_code == 422


def test_empty_company_name():
    response = client.post(
        "/api/analyze",
        json={"company": "   "}
    )

    assert response.status_code == 400


def test_successful_analysis(monkeypatch):
    monkeypatch.setattr(main, "API_KEY", "test-key")

    financial_data = {
        "company_name": "Test Company",
        "ticker": "TEST.NS",
        "latest_available_price": 100,
        "one_year_price_change_percent": 5
    }

    agents = {
        "bull": {"view": "Positive", "message": "Positive signals"},
        "bear": {"view": "Cautious", "message": "Potential risks"},
        "neutral": {"view": "Neutral", "message": "Balanced view"},
        "judge": {"view": "Balanced", "message": "Final conclusion"}
    }

    monkeypatch.setattr(
        main, "get_stock_data",
        lambda company: financial_data
    )

    monkeypatch.setattr(
        main, "run_ai_analysis",
        lambda company, data: agents
    )

    response = client.post(
        "/api/analyze",
        json={"company": "TEST"}
    )

    assert response.status_code == 200

    result = response.json()

    assert result["ticker"] == "TEST.NS"
    assert len(result["agents"]) == 4
    assert result["agents"]["judge"]["view"] == "Balanced"
    assert result["source"] == "Yahoo Finance via yfinance"


def test_stock_data_failure(monkeypatch):
    monkeypatch.setattr(main, "API_KEY", "test-key")

    def fail_stock_data(company):
        raise ValueError("No historical data found")

    monkeypatch.setattr(
        main, "get_stock_data", fail_stock_data
    )

    response = client.post(
        "/api/analyze",
        json={"company": "INVALID"}
    )

    assert response.status_code == 400
    assert "No historical data found" in response.json()["detail"]


def test_missing_api_key(monkeypatch):
    monkeypatch.setattr(main, "API_KEY", None)

    response = client.post(
        "/api/analyze",
        json={"company": "TCS"}
    )

    assert response.status_code == 500
    assert "Gemini API key missing" in response.json()["detail"]
