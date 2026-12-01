
from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from sqlalchemy import text

from app.database import get_db
from app.routes import pacientes
from app.routes import atendentes
from app.routes import pacientes, atendentes, filas
from app.routes import pacientes, atendentes, filas, senhas
from app.routes import pacientes, atendentes, filas, senhas, atendimentos


# Inicialização da aplicação
app = FastAPI(
    title="Clinic Flow API",
    description="API para gerenciamento de uma clínica odontológica",
    version="1.0.0"
)

# registro de rotas

app.include_router(pacientes.router)
app.include_router(atendentes.router)
app.include_router(filas.router)
app.include_router(senhas.router)
app.include_router(atendimentos.router)



# Rota inicial
@app.get("/")
def home():
    return {
        "mensagem": "API Clinic Flow funcionando!"
    }


# Testar conexão com o banco de dados
@app.get("/db-check")
def verificar_banco(db: Session = Depends(get_db)):
    db.execute(text("SELECT 1"))

    return {
        "mensagem": "Conexão com o banco realizada com sucesso!",
        "status": "conectado"
    }
