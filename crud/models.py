from pydantic import BaseModel, Field

class PersonagemComum(BaseModel):
    nome: str = Field
    casa: str
    titulo: str
    vivo: bool
    idade: int