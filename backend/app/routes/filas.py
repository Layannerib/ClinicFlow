
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.fila import Fila
from app.schemas.fila import FilaCreate, FilaResponse


router = APIRouter(
    prefix="/filas",
    tags=["Filas"]
)


# Cadastrar fila
@router.post("/", response_model=FilaResponse)
def cadastrar_fila(
    fila: FilaCreate,
    db: Session = Depends(get_db)
):
    nova_fila = Fila(**fila.model_dump())

    db.add(nova_fila)
    db.commit()
    db.refresh(nova_fila)

    return nova_fila


# Listar filas
@router.get("/", response_model=list[FilaResponse])
def listar_filas(db: Session = Depends(get_db)):
    filas = db.query(Fila).all()

    return filas
