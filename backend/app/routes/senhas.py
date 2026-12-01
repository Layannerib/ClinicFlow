
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError

from app.database import get_db
from app.models.senha import Senha
from app.schemas.senha import (
    SenhaCreate,
    SenhaAssociarPaciente,
    SenhaResponse
)


router = APIRouter(
    prefix="/senhas",
    tags=["Senhas"]
)


# Gerar senha
@router.post("/", response_model=SenhaResponse)
def gerar_senha(
    senha: SenhaCreate,
    db: Session = Depends(get_db)
):
    try:
        db.execute(
            text("CALL sp_gerar_senha(:codigo, :id_fila)"),
            {
                "codigo": senha.codigo,
                "id_fila": senha.id_fila
            }
        )

        db.commit()

        nova_senha = db.query(Senha).filter(
            Senha.codigo == senha.codigo.strip()
        ).first()

        if not nova_senha:
            raise HTTPException(
                status_code=500,
                detail="Não foi possível localizar a senha gerada."
            )

        return nova_senha

    except SQLAlchemyError as erro:
        db.rollback()

        mensagem = str(erro.orig)

        if "Codigo de senha ja existe" in mensagem:
            raise HTTPException(
                status_code=409,
                detail="Já existe uma senha cadastrada com esse código."
            )

        if "Fila nao encontrada" in mensagem:
            raise HTTPException(
                status_code=404,
                detail="Fila não encontrada."
            )

        if "Codigo da senha obrigatorio" in mensagem:
            raise HTTPException(
                status_code=422,
                detail="O código da senha é obrigatório."
            )

        raise HTTPException(
            status_code=500,
            detail="Erro ao gerar senha."
        )


# Associar paciente à senha
@router.put(
    "/{id_senha}/associar-paciente",
    response_model=SenhaResponse
)
def associar_paciente(
    id_senha: int,
    dados: SenhaAssociarPaciente,
    db: Session = Depends(get_db)
):
    try:
        db.execute(
            text(
                "CALL sp_associar_paciente_senha"
                "(:id_senha, :id_paciente)"
            ),
            {
                "id_senha": id_senha,
                "id_paciente": dados.id_paciente
            }
        )

        db.commit()

        senha_atualizada = db.query(Senha).filter(
            Senha.id_senha == id_senha
        ).first()

        if not senha_atualizada:
            raise HTTPException(
                status_code=404,
                detail="Senha não encontrada."
            )

        return senha_atualizada

    except SQLAlchemyError as erro:
        db.rollback()

        mensagem = str(erro.orig)

        if "Senha nao encontrada" in mensagem:
            raise HTTPException(
                status_code=404,
                detail="Senha não encontrada."
            )

        if "Paciente nao encontrado" in mensagem:
            raise HTTPException(
                status_code=404,
                detail="Paciente não encontrado."
            )

        if "ja possui um paciente associado" in mensagem:
            raise HTTPException(
                status_code=409,
                detail="Esta senha já possui um paciente associado."
            )

        if "Somente senhas aguardando" in mensagem:
            raise HTTPException(
                status_code=409,
                detail="Somente senhas aguardando podem receber um paciente."
            )

        raise HTTPException(
            status_code=500,
            detail="Erro ao associar paciente à senha."
        )


# Listar senhas
@router.get("/", response_model=list[SenhaResponse])
def listar_senhas(db: Session = Depends(get_db)):
    try:
        senhas = db.query(Senha).all()
        return senhas

    except SQLAlchemyError:
        db.rollback()

        raise HTTPException(
            status_code=500,
            detail="Erro ao consultar as senhas."
        )
