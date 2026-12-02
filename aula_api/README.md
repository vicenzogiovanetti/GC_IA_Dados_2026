# API Casa de Sucos

API desenvolvida em Python com FastAPI para gerenciar o cadastro de sucos e consultar informações nutricionais de frutas. A aplicação consome dados da API pública [Fruityvice](https://fruityvice.com) para calcular automaticamente o total de calorias e açúcar de cada receita (considerando 100 g por fruta).

## Tecnologias

* Python 3
* FastAPI
* Uvicorn
* Requests
* Pydantic

## Como rodar o projeto

1. Acesse a pasta do projeto pelo terminal:
```bash
cd aula_api
```

2. Crie e ative o ambiente virtual:
```bash
# macOS / Linux
python3 -m venv .venv
source .venv/bin/activate

# Windows
python -m venv .venv
.venv\Scripts\activate
```

3. Instale as dependências:
```bash
pip install -r requirements.txt
```

4. Inicie o servidor local (ajuste `api` caso o seu arquivo `.py` tenha outro nome):
```bash
uvicorn api:app --reload
```

Com o servidor rodando, a API fica acessível em `http://127.0.0.1:8000` e a interface de testes (Swagger) em `http://127.0.0`.

## Endpoints

### `GET /frutas/{nome}`
Busca uma fruta pelo nome em inglês na Fruityvice (ex: `banana`, `strawberry`) e retorna apenas nome, calorias e açúcar referentes a uma porção de 100 g.

Exemplo de resposta (`200 OK`):
```json
{
  "nome": "Banana",
  "calorias": 96,
  "acucar": 17.2
}
```

### `POST /sucos`
Recebe o nome do suco, uma lista de frutas e a descrição do sabor. Consulta cada fruta na API externa, soma as calorias e o açúcar e salva o registro em memória.

Corpo da requisição:
```json
{
  "nome": "Vitamina Tropical",
  "frutas": ["banana", "strawberry"],
  "tem_gosto_de": "Tamarindo"
}
```

Exemplo de resposta (`201 Created`):
```json
{
  "id": 1,
  "nome": "Vitamina Tropical",
  "frutas": [
    "banana",
    "strawberry"
  ],
  "tem_gosto_de": "Tamarindo",
  "total_calorias": 125,
  "total_acucar": 22.6
}
```

### `GET /sucos`
Retorna a lista com todos os sucos cadastrados na sessão atual e seus totais nutricionais.

Exemplo de resposta (`200 OK`):
```json
[
  {
    "id": 1,
    "nome": "Vitamina Tropical",
    "frutas": [
      "banana",
      "strawberry"
    ],
    "tem_gosto_de": "Tamarindo",
    "total_calorias": 125,
    "total_acucar": 22.6
  }
]
```

## Erros tratados

* `404 Not Found`: devolvido quando alguma fruta informada na busca ou na receita não existe na base da Fruityvice (`{"detail": "Fruta não encontrada"}`).
* `502 Bad Gateway`: devolvido caso a API da Fruityvice apresente falha de conexão (`{"detail": "Erro na consulta externa"}`).
