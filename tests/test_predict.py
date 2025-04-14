from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_predict_valid_input():
    response = client.post("/iris/", json={
        "sepal_length": 5.1,
        "sepal_width": 3.5,
        "petal_length": 1.4,
        "petal_width": 0.2
    })
    assert response.status_code == 200
    assert "predicted_class" in response.json()

def test_predict_negative_input():
    response = client.post("/iris/", json={
        "sepal_length": -1.0,
        "sepal_width": 2.0,
        "petal_length": 1.0,
        "petal_width": 0.1
    })
    assert response.status_code == 422
