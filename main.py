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