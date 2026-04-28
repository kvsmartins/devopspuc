from fastapi import FastAPI
import random
from calculadora import soma

app = FastAPI()


@app.get("/")
async def root():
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
    resultado = soma(a, b)
    return {"resultado": resultado}