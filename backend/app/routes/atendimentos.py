
from datetime import datetime

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import text

from app.database import get_db
from app.models.atendimento import Atendimento
from app.schemas.atendimento import AtendimentoCreate, AtendimentoResponse


router = APIRouter(
    prefix="/atendimentos",
    tags=["Atendimentos"]
)


# Iniciar atendimento
@router.post("/", response_model=AtendimentoResponse)
def iniciar_atendimento(
    dados: AtendimentoCreate,
    db: Session = Depends(get_db)
):
    db.execute(
        text(
            "CALL sp_registrar_atendimento(:id_senha, :id_atendente)"
        ),
        {
            "id_senha": dados.id_senha,
            "id_atendente": dados.id_atendente
        }
    )

    db.commit()

    atendimento = db.query(Atendimento).filter(
        Atendimento.id_senha == dados.id_senha
    ).first()

    if not atendimento:
        raise HTTPException(
            status_code=500,
            detail="Não foi possível localizar o atendimento registrado."
        )

    return atendimento


# Finalizar atendimento
@router.put("/{id_atendimento}/finalizar", response_model=AtendimentoResponse)
def finalizar_atendimento(
    id_atendimento: int,
    db: Session = Depends(get_db)
):
    atendimento = db.query(Atendimento).filter(
        Atendimento.id_atendimento == id_atendimento
    ).first()

    if not atendimento:
        raise HTTPException(
            status_code=404,
            detail="Atendimento não encontrado."
        )

    if atendimento.fim is not None:
        raise HTTPException(
            status_code=400,
            detail="Este atendimento já foi finalizado."
        )

    atendimento.fim = datetime.now()

    db.commit()
    db.refresh(atendimento)

    return atendimento
