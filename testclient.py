# tests/test_app.py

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


def test_rota_workflow():
    response = client.get("/workflow")
    assert response.status_code == 200
    assert response.json()["message"] == "Workflow executado com sucesso"


def test_rota_pullrequest():
    response = client.get("/pullrequest")
    assert response.status_code == 200
    assert response.json()["message"] == "Pull Request validado com sucesso"


def test_tipo_resposta():
    response = client.get("/")
    assert isinstance(response.json(), dict)