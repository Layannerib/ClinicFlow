
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.paciente import Paciente
from app.schemas.paciente import PacienteCreate, PacienteResponse


router = APIRouter(
    prefix="/pacientes",
    tags=["Pacientes"]
)


# Cadastrar paciente
@router.post("/", response_model=PacienteResponse)
def cadastrar_paciente(
    paciente: PacienteCreate,
    db: Session = Depends(get_db)
):
    paciente_existente = db.query(Paciente).filter(
        Paciente.cpf == paciente.cpf
    ).first()

    if paciente_existente:
        raise HTTPException(
            status_code=400,
            detail="Já existe um paciente cadastrado com esse CPF."
        )

    novo_paciente = Paciente(**paciente.model_dump())

    db.add(novo_paciente)
    db.commit()
    db.refresh(novo_paciente)

    return novo_paciente


# Listar pacientes
@router.get("/", response_model=list[PacienteResponse])
def listar_pacientes(db: Session = Depends(get_db)):
    pacientes = db.query(Paciente).all()

    return pacientes
