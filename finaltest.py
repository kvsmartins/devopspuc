from fastapi import FastAPI
from fastapi.testclient import TestClient
import random
import pytest

# =========================
# LÓGICA (calculadora)
# =========================

def soma(a, b):
    return a + b

def subtracao(a, b):
    return a - b

def multiplicacao(a, b):
    return a * b

def divisao(a, b):
    if b == 0:
        raise ValueError("Divisão por zero não permitida")
    return a / b


# =========================
# API (FastAPI)
# =========================

app = FastAPI()

@app.get("/")
def root():
    numero = random.randint(1, 100)
    return {
        "message": "Hello World",
        "numero_aleatorio": numero
    }

@app.get("/test1")
def test1():
    numero = random.randint(1, 10)
    return {
        "message": "Teste concluído",
        "resultado_random": numero
    }

@app.get("/soma")
def rota_soma(a: int, b: int):
    return {"resultado": soma(a, b)}


# =========================
# TESTES (pytest)
# =========================

client = TestClient(app)


# 🔹 Testes da API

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


# 🔹 Testes da lógica

def test_soma():
    assert soma(2, 3) == 5

def test_subtracao():
    assert subtracao(5, 3) == 2

def test_multiplicacao():
    assert multiplicacao(2, 4) == 8

def test_divisao():
    assert divisao(10, 2) == 5

def test_divisao_por_zero():
    with pytest.raises(ValueError):
        divisao(10, 0)