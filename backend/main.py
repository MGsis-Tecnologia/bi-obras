from fastapi import FastAPI, Depends, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from database import Base, engine, get_db
from models import ImportacaoLog, CaixaTransacao, CentroCusto, PlanoConta
from schemas import (
    ImportacaoLogSchema, CaixaTransacaoDetailSchema,
    CentroCustoSchema, PlanoContaSchema
)
from services import AnalisesService
from import_service import ImportacaoService
from datetime import datetime, timedelta
from typing import List, Optional

# Criar tabelas
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="BI Obras - API",
    description="API para Business Intelligence de Controle de Despesas de Obras",
    version="1.0.0"
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ==================== ROTAS DE SAÚDE ====================
@app.get("/")
def root():
    return {"message": "BI Obras API v1.0", "status": "online"}


@app.get("/health")
def health():
    return {"status": "healthy"}


# ==================== ROTAS DE IMPORTAÇÃO ====================
@app.post("/api/import/centro-custo")
def importar_centro_custo(arquivo: UploadFile = File(...), db: Session = Depends(get_db)):
    """Importa tabela de centros de custo"""
    resultado = ImportacaoService.importar_centro_custo(db, arquivo)
    return resultado


@app.post("/api/import/plano-conta")
def importar_plano_conta(arquivo: UploadFile = File(...), db: Session = Depends(get_db)):
    """Importa tabela de plano de contas"""
    resultado = ImportacaoService.importar_plano_conta(db, arquivo)
    return resultado


@app.post("/api/import/caixa")
def importar_caixa(arquivo: UploadFile = File(...), db: Session = Depends(get_db)):
    """Importa transações de caixa/banco"""
    resultado = ImportacaoService.importar_caixa(db, arquivo)
    return resultado


# ==================== ROTAS DE CONSULTA ====================
@app.get("/api/obras")
def listar_obras(db: Session = Depends(get_db)):
    """Lista todas as obras (centros de custo)"""
    obras = AnalisesService.obter_obras(db)
    return {"obras": obras, "total": len(obras)}


@app.get("/api/obras/{centro_custo_id}/resumo")
def resumo_obra(centro_custo_id: str, db: Session = Depends(get_db)):
    """Resumo financeiro de uma obra"""
    resumo = AnalisesService.obter_resumo_obra(db, centro_custo_id)
    return resumo


@app.get("/api/obras/{centro_custo_id}/dre")
def dre_obra(
    centro_custo_id: str,
    data_inicio: Optional[str] = None,
    data_fim: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """Demonstração de Resultado do Exercício (DRE) de uma obra"""
    try:
        data_start = datetime.fromisoformat(data_inicio) if data_inicio else None
        data_end = datetime.fromisoformat(data_fim) if data_fim else None

        dre = AnalisesService.calcular_dre(db, centro_custo_id, data_start, data_end)
        return dre
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.get("/api/obras/comparativo")
def comparativo_obras(db: Session = Depends(get_db)):
    """Comparativo financeiro entre obras"""
    comparacao = AnalisesService.comparar_obras(db)
    return {"obras": comparacao}


@app.get("/api/obras/{centro_custo_id}/evolucao")
def evolucao_obra(
    centro_custo_id: str,
    agrupamento: str = "mes",
    db: Session = Depends(get_db)
):
    """Evolução financeira por período (mês, trimestre, ano)"""
    evolucao = AnalisesService.evoluir_por_periodo(db, centro_custo_id, agrupamento)
    return {"evolucao": evolucao}


# ==================== ROTAS DE DADOS ====================
@app.get("/api/transacoes")
def listar_transacoes(
    centro_custo_id: Optional[str] = None,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    """Lista transações com filtro opcional por obra"""
    query = db.query(CaixaTransacao)

    if centro_custo_id:
        query = query.filter(CaixaTransacao.centro_custo_id == centro_custo_id)

    total = query.count()
    transacoes = query.offset(skip).limit(limit).all()

    return {
        "total": total,
        "skip": skip,
        "limit": limit,
        "transacoes": [CaixaTransacaoDetailSchema.from_orm(t) for t in transacoes]
    }


@app.get("/api/centros-custo")
def listar_centros_custo(db: Session = Depends(get_db)):
    """Lista todos os centros de custo"""
    centros = db.query(CentroCusto).all()
    return {
        "total": len(centros),
        "centros": [CentroCustoSchema.from_orm(c) for c in centros]
    }


@app.get("/api/planos-conta")
def listar_planos_conta(db: Session = Depends(get_db)):
    """Lista todos os planos de conta"""
    planos = db.query(PlanoConta).all()
    return {
        "total": len(planos),
        "planos": [PlanoContaSchema.from_orm(p) for p in planos]
    }


# ==================== ROTAS DE IMPORTAÇÃO ====================
@app.get("/api/importacao/logs")
def listar_logs_importacao(
    skip: int = 0,
    limit: int = 50,
    db: Session = Depends(get_db)
):
    """Lista histórico de importações"""
    total = db.query(ImportacaoLog).count()
    logs = db.query(ImportacaoLog).order_by(
        ImportacaoLog.data_importacao.desc()
    ).offset(skip).limit(limit).all()

    return {
        "total": total,
        "logs": [ImportacaoLogSchema.from_orm(log) for log in logs]
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
