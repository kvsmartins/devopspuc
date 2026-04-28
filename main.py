# main.py

from fastapi import FastAPI
import random

app = FastAPI()


@app.get("/")
async def root():
    numero = random.randint(1, 100)
    return {
        "message": "Hello World",
        "numero_aleatorio": numero
    }


@app.get("/test1")
def test():
    numero = random.randint(1, 10)
    return {
        "message": "Teste concluído",
        "resultado_random": numero
    }


@app.get("/workflow")
def workflow():
    return {
        "message": "Workflow executado com sucesso"
    }


@app.get("/pullrequest")
def pull_request():
    return {
        "message": "Pull Request validado com sucesso"
    }


# Funções auxiliares para evitar erro no pytest
# (caso ainda exista import antigo no test_app.py)

def soma(a, b):
    return a + b


def subtracao(a, b):
    return a - b


def multiplicacao(a, b):
    return a * b


def divisao(a, b):
    if b == 0:
        return "Erro: divisão por zero"
    return a / b