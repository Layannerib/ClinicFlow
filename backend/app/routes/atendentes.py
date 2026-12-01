
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.atendente import Atendente
from app.schemas.atendente import AtendenteCreate, AtendenteResponse


router = APIRouter(
    prefix="/atendentes",
    tags=["Atendentes"]
)


# Cadastrar atendente
@router.post("/", response_model=AtendenteResponse)
def cadastrar_atendente(
    atendente: AtendenteCreate,
    db: Session = Depends(get_db)
):
    novo_atendente = Atendente(**atendente.model_dump())

    db.add(novo_atendente)
    db.commit()
    db.refresh(novo_atendente)

    return novo_atendente


# Listar atendentes
@router.get("/", response_model=list[AtendenteResponse])
def listar_atendentes(db: Session = Depends(get_db)):
    atendentes = db.query(Atendente).all()

    return atendentes
