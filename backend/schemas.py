from pydantic import BaseModel
from datetime import datetime
from decimal import Decimal
from typing import Optional, List


class MoedaSchema(BaseModel):
    moeda_id: int
    moeda_sigla: str
    moeda_descricao: Optional[str] = None

    class Config:
        from_attributes = True


class CentroCustoSchema(BaseModel):
    centro_custo_id: str
    centro_custo_codigo: str
    centro_custo_descricao: str

    class Config:
        from_attributes = True


class PlanoContaSchema(BaseModel):
    plano_conta_id: int
    plano_conta_codigo: str
    plano_conta_descricao: str
    tipo_movimentacao: Optional[str] = "DEBITO"
    grupo_principal: Optional[str] = None

    class Config:
        from_attributes = True


class CaixaSchema(BaseModel):
    caixa_id: str
    caixa_descricao: str
    caixa_tipo: Optional[str] = None

    class Config:
        from_attributes = True


class CaixaTransacaoSchema(BaseModel):
    id: Optional[int] = None
    caixa_data_emissao: datetime
    centro_custo_id: Optional[str] = None
    plano_conta_id: int
    caixa_id: str
    caixa_valor_documento: Decimal
    moeda_id: int
    descricao: Optional[str] = None

    class Config:
        from_attributes = True


class CaixaTransacaoDetailSchema(CaixaTransacaoSchema):
    centro_custo: Optional[CentroCustoSchema] = None
    plano_conta: PlanoContaSchema
    caixa: CaixaSchema
    moeda: MoedaSchema
    data_criacao: datetime
    data_atualizacao: datetime


class ImportacaoLogSchema(BaseModel):
    id: Optional[int] = None
    arquivo_nome: str
    tipo_arquivo: str
    data_importacao: datetime
    total_registros: int
    registros_importados: int
    registros_erro: int
    status: str
    mensagem_erro: Optional[str] = None

    class Config:
        from_attributes = True


class ObraResumoSchema(BaseModel):
    obra_nome: str
    centro_custo_id: str
    total_receitas: Decimal
    total_despesas: Decimal
    saldo: Decimal
    transacoes_count: int


class DREResultadoSchema(BaseModel):
    grupo_principal: str
    valor: Decimal
    percentual: Optional[float] = None


class DRECompletoSchema(BaseModel):
    obra_nome: str
    centro_custo_id: str
    periodo: str
    receitas: List[DREResultadoSchema]
    custos_diretos: List[DREResultadoSchema]
    despesas_operacionais: List[DREResultadoSchema]
    lucro_bruto: Decimal
    resultado_operacional: Decimal
    resultado_liquido: Decimal
