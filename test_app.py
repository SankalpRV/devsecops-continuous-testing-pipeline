import pytest
from app import app


# -------------------------------------------------------------------
# FIXTURE: Creates in-memory client
# -------------------------------------------------------------------
@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client


# -------------------------------------------------------------------
# TEST 1: Health Check Endpoint
# -------------------------------------------------------------------
def test_health_check(client):
    response = client.get('/health')
    assert response.status_code == 200
    data = response.get_json()
    assert data["status"] == "healthy"
    assert data["service"] == "payment-calculator-api"


# -------------------------------------------------------------------
# TEST 2: Valid Tax Calculation (Success case)
# -------------------------------------------------------------------
def test_calculate_tax_success(client):
    payload = {"amount": 100, "tax_rate": 15}
    response = client.post('/api/calculate', json=payload)
    assert response.status_code == 200
    data = response.get_json()
    assert data["tax_amount"] == 15.0
    assert data["total"] == 115.0


# -------------------------------------------------------------------
# TEST 3: Missing JSON fields
# -------------------------------------------------------------------
def test_calculate_tax_missing_fields(client):
    payload = {"amount": 100}
    response = client.post('/api/calculate', json=payload)
    assert response.status_code == 400
    data = response.get_json()
    assert "error" in data


# -------------------------------------------------------------------
# TEST 4: Invalid Data Types
# -------------------------------------------------------------------
def test_calculate_tax_invalid_data_type(client):
    payload = {"amount": "invalid_string", "tax_rate": 10}
    response = client.post('/api/calculate', json=payload)
    assert response.status_code == 400
    data = response.get_json()
    assert "error" in data


# -------------------------------------------------------------------
# TEST 5: Negative Values
# -------------------------------------------------------------------
def test_calculate_tax_negative_numbers(client):
    payload = {"amount": -50, "tax_rate": 10}
    response = client.post('/api/calculate', json=payload)
    assert response.status_code == 400
    data = response.get_json()
    assert "Values cannot be negative" in data["error"]
