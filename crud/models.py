from sqlmodel import SQLModel, Field

class PersonagemComum(SQLModel):
    nome: str = Field(min_length=1)
    casa: str = Field(min_length=1)
    titulo: str | None = None
    vivo: bool = True
    idade: int | None = Field(default=None, ge=0)

class Personagem(PersonagemComum, table=True):
    id: int | None = Field(default=None, primary_key=True)

class CadastroWesteros(PersonagemComum):
    pass


class LerPersonagem(PersonagemComum):
    id: int

class AtualizarPersonagem(SQLModel):
    nome: str | None = Field(default=None, min_length=1)
    casa: str | None = Field(default=None, min_length=1)
    titulo: str | None = None
    vivo: bool | None = None
    idade: int | None = Field(default=None, ge=0)

