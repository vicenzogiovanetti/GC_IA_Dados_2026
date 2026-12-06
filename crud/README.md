# Cidadela de Westeros

API para cadastrar, consultar, atualizar e remover personagens de Westeros. Feita com FastAPI, validação com Pydantic e banco SQLite com SQLModel.

## Tecnologias

- Python 3.11 ou superior
- FastAPI
- Uvicorn
- SQLModel (SQLite)

## Como instalar

Na pasta do projeto, crie e ative um ambiente virtual:

```
python -m venv .venv
.venv\Scripts\Activate.ps1
```

Instale as dependências:

```
python -m pip install -r requirements.txt
```

## Como rodar

```
python -m uvicorn main:app --reload --port 8001
```

Com o servidor rodando, acesse a documentação interativa em:

- http://127.0.0.1:8001/docs

O banco SQLite (`personagens.db`) é criado automaticamente na primeira execução.

## Modelo de personagem

| Campo  | Tipo    | Regra                              |
|--------|---------|------------------------------------|
| id     | inteiro | gerado automaticamente             |
| nome   | texto   | obrigatório                        |
| casa   | texto   | obrigatório (ex.: Stark)           |
| titulo | texto   | opcional (ex.: Rei do Norte)       |
| idade  | inteiro | opcional, não pode ser negativa    |
| vivo   | booleano| padrão true                        |

Exemplo:

```json
{
  "nome": "Arya Stark",
  "casa": "Stark",
  "titulo": "Ninguém",
  "idade": 18,
  "vivo": true
}
```

## Endpoints

| Método | Rota                    | O que faz                                   | Status esperado        |
|--------|-------------------------|---------------------------------------------|------------------------|
| POST   | /personagens            | cadastra um personagem                      | 201                    |
| GET    | /personagens            | lista todos (filtro opcional ?casa=Stark)   | 200                    |
| GET    | /personagens/{id}       | busca um personagem                         | 200, ou 404 se não existir |
| PUT    | /personagens/{id}       | atualiza um personagem (campos enviados)    | 200, ou 404 se não existir |
| DELETE | /personagens/{id}       | remove um personagem                        | 204, ou 404 se não existir |

Dados inválidos, como nome ausente ou idade negativa, retornam 422.

## Testes pelo Swagger

Todas as rotas foram testadas pela página `/docs`.

### POST /personagens

![Cadastro de personagem](prints/post.png)

### GET /personagens

![Listagem de personagens](prints/get.png)

### PUT /personagens/{id}

![Atualização de personagem](prints/put.png)

### DELETE /personagens/{id}

![Remoção de personagem](prints/delete.png)

## Estrutura do projeto

```
crud/
├── main.py          # rotas da API
├── models.py        # modelos de dados e validação
├── database.py      # conexão com o SQLite
├── requirements.txt # dependências
├── prints/          # imagens da documentação
└── README.md
```