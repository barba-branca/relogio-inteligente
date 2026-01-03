from fastapi.testclient import TestClient
from main import app
from datetime import datetime

client = TestClient(app)

def test_analisar_sinais_perigo():
    payload = {
        "bpm": 130,
        "movimento_nivel": 1,
        "timestamp": datetime.now().isoformat(),
        "usuario_id": "user_1"
    }
    response = client.post("/analisar_sinais", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "PERIGO"

def test_analisar_sinais_exercicio():
    payload = {
        "bpm": 130,
        "movimento_nivel": 5,
        "timestamp": datetime.now().isoformat(),
        "usuario_id": "user_1"
    }
    response = client.post("/analisar_sinais", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "OK"

def test_analisar_sinais_normal():
    payload = {
        "bpm": 80,
        "movimento_nivel": 0,
        "timestamp": datetime.now().isoformat(),
        "usuario_id": "user_1"
    }
    response = client.post("/analisar_sinais", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "NORMAL"

def test_analisar_sinais_invalid_input():
    # Invalid movimento_nivel (out of range)
    payload = {
        "bpm": 80,
        "movimento_nivel": 11,
        "timestamp": datetime.now().isoformat(),
        "usuario_id": "user_1"
    }
    response = client.post("/analisar_sinais", json=payload)
    assert response.status_code == 422
