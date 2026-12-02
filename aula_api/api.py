import requests
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

url_casa_suco = "https://www.fruityvice.com/api/fruit/"

sucos = []

class SucoNovo(BaseModel):
    nome: str
    frutas: list[str]   
    tem_gosto_de: str

def dados_fruta(nome_fruta: str) -> dict:
    resposta = requests.get(f"{url_casa_suco}/{nome_fruta.strip().lower()}")

    if resposta.status_code == 404
        raise HTTPException(
            status_code=404,
            detail="Fruta não encontrada"
        )
    elif resposta.status_code != 200:
        raise HTTPException(
            status_code=502,
            detail="Erro na consulta externa"
        )
    dados = resposta.json()
    nutricao = dados.get("nutritions", {})
    return {
        "nome": dados.get("name"),
        "calorias": nutricao.get("calories", 0),
        "acucar": nutricao.get("sugar",0)
    }
 
@app.get("/frutas/{nome}")
def listar_fruta(nome: str):
    return dados_fruta(nome)

@app.post("/sucos", status_code=201)
def cadastrar_suco(suco: SucoNovo):
    total_calorias = 0
    total_acucar = 0.0
    frutas_formatadas = []

    for fruta in suco.frutas:
        fruta_limpa 


@app.get("/itens/{item_id}")
def ler_item(item_id:int):
    return {"item_id": item_id}

@app 