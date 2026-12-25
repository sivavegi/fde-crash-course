from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_create_and_get_loan():
    loan = {"loan_id": "L-1001", "borrower": "Acme Corp", "balance": 250000}
    assert client.post("/loans", json=loan).status_code == 201
    r = client.get("/loans/L-1001")
    assert r.status_code == 200
    assert r.json()["borrower"] == "Acme Corp"


def test_missing_loan_returns_404():
    r = client.get("/loans/L-9999")
    assert r.status_code == 404
    assert "not found" in r.json()["detail"]


def test_bad_data_returns_422():
    r = client.post("/loans", json={"loan_id": "LN-1", "borrower": "X", "balance": -5})
    assert r.status_code == 422
    fields = {e["loc"][-1] for e in r.json()["detail"]}
    assert fields == {"loan_id", "balance"}
