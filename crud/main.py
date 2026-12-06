from fastapi import FastAPI

app = FastAPI()

@app.get("/oi")
async def read_root():
    return {"message": "Olá, cidadão de Westeros"}
 