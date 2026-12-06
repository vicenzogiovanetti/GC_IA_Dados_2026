from contextlib import asynccontextmanager

from fastapi import Depends, FastAPI, HTTPException, status
from sqlmodel import Session, select

from database import criar_tabelas, get_session
from models import Personagem, CadastroWesteros, LerPersonagem, AtualizarPersonagem


@asynccontextmanager
async def lifespan(app: FastAPI):
    criar_tabelas()
    yield


app = FastAPI(lifespan=lifespan)

def buscar_ou_404(id:int, session: Session) -> Personagem:
    personagem = session.get(Personagem, id)
    if personagem is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Personagem não encontrado")
    return personagem

@app.post("/personagens", response_model=LerPersonagem, status_code=status.HTTP_201_CREATED)
def criar_personagem(dados: CadastroWesteros, session: Session = Depends(get_session)):
    personagem = Personagem(**dados.model_dump())
    session.add(personagem)
    session.commit()
    session.refresh(personagem)
    return personagem

@app.get("/personagens", response_model=list[LerPersonagem])
def listar_personagens(casa:str | None = None, session: Session = Depends(get_session)):
    query = select(Personagem)
    if casa is not None:
        query = query.where(Personagem.casa == casa)
    return session.exec(query).all()

       
@app.get("/personagens/{id}", response_model=LerPersonagem)
def ler_personagem(id: int, session: Session = Depends(get_session)):
    return buscar_ou_404(id, session)

@app.put("/personagens/{id}", response_model=LerPersonagem)
def atualizar_personagem(id: int, dados: AtualizarPersonagem, session: Session = Depends(get_session)):
    personagem = buscar_ou_404(id, session)
    personagem_data = dados.model_dump(exclude_unset=True)
    for key, value in personagem_data.items():
        setattr(personagem, key, value)
    session.add(personagem)
    session.commit()
    session.refresh(personagem)
    return personagem

@app.delete("/personagens/{id}", status_code=status.HTTP_204_NO_CONTENT)
def deletar_personagem(id: int, session: Session = Depends(get_session)):
    personagem = buscar_ou_404(id, session)
    session.delete(personagem)
    session.commit()
    return None
