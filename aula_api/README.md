# 🍹 API Casa de Sucos

API desenvolvida em Python com **FastAPI** para o gerenciamento de uma Casa de Sucos. A aplicação integra-se à API pública [Fruityvice](https://www.fruityvice.com/) para consultar dados nutricionais de frutas (baseados em porções de 100 g) e calcular automaticamente o total de calorias e açúcar de cada suco cadastrado.

---

## 🚀 Tecnologias Utilizadas

* **Python 3**
* **FastAPI** — Framework web para construção da API.
* **Uvicorn** — Servidor ASGI para execução da aplicação.
* **Requests** — Biblioteca para consumo da API externa Fruityvice.
* **Pydantic** — Validação e tipagem dos dados de entrada (`SucoNovo`).

---

## ⚙️ Como Instalar e Executar

### 1. Acesse a pasta do projeto
```bash
cd GC_IA_Dados_2026
```

### 2. Crie e ative o ambiente virtual
**No macOS / Linux:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

**No Windows:**
```bash
python -m venv .venv
.venv\Scripts\activate
```

### 3. Instale as dependências
```bash
pip install -r requirements.txt
```
*(Caso ainda não tenha o arquivo `requirements.txt`, instale diretamente com: `pip install fastapi uvicorn requests pydantic`)*

### 4. Inicie o servidor
Execute o comando abaixo substituindo `api` pelo nome exato do seu arquivo `.py`, caso seja diferente:
```bash
uvicorn api:app --reload
```

Após iniciar, acesse:
* **URL Base da API:** `http://127.0.0.1:8000`
* **Documentação Interativa (Swagger):** `http://127.0.0`

---

## 📌 Endpoints da API

### 1. Consultar Fruta
* **Método:** `GET`
* **Rota:** `/frutas/{nome}`
* **Descrição:** Consulta uma fruta na API Fruityvice (informar o nome em inglês, como `banana` ou `strawberry`) e retorna nome, calorias e açúcar referentes a 100 g.

**Exemplo de Resposta (`200 OK`):**
```json
{
  "nome": "Banana",
  "calorias": 96,
  "acucar": 17.2
}
```

---

### 2. Cadastrar Suco
* **Método:** `POST`
* **Rota:** `/sucos`
* **Descrição:** Recebe os dados do suco, consulta 100 g de cada fruta informada na Fruityvice, calcula o total de calorias e açúcar, armazena em memória e retorna o suco criado.

**Corpo da Requisição (JSON):**
```json
{
  "nome": "Vitamina Tropical",
  "frutas": ["banana", "strawberry"],
  "tem_gosto_de": "Tamarindo"
}
```

**Exemplo de Resposta (`201 Created`):**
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

---

### 3. Listar Sucos Cadastrados
* **Método:** `GET`
* **Rota:** `/sucos`
* **Descrição:** Retorna todos os sucos cadastrados na sessão atual com suas respectivas informações nutricionais.

**Exemplo de Resposta (`200 OK`):**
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

---

## ⚠️ Tratamento de Erros

* **`404 Not Found`:** Retornado quando uma fruta informada na consulta ou na lista de ingredientes do suco não existe na base da Fruityvice.
  ```json
  {
    "detail": "Fruta não encontrada"
  }
  ```
* **`502 Bad Gateway`:** Retornado caso ocorra alguma falha de comunicação com o serviço externo da Fruityvice.
  ```json
  {
    "detail": "Erro na consulta externa"
  }
  ```
