from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_rota_principal():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["message"] == "Hello World"


def test_rota_test1():
    response = client.get("/test1")
    assert response.status_code == 200
    assert response.json()["message"] == "Teste concluído"


def test_rota_soma():
    response = client.get("/soma?a=2&b=3")
    assert response.status_code == 200
    assert response.json()["resultado"] == 5