from sqlalchemy.orm import Session
from sqlalchemy import func, and_
from models import CaixaTransacao, PlanoConta, CentroCusto
from schemas import ObraResumoSchema, DRECompletoSchema, DREResultadoSchema
from decimal import Decimal
from datetime import datetime
from typing import List, Optional, Dict


class AnalisesService:
    @staticmethod
    def obter_obras(db: Session) -> List[Dict]:
        """Retorna lista de todas as obras (centros de custo)"""
        obras = db.query(CentroCusto).all()
        return [
            {
                "centro_custo_id": obra.centro_custo_id,
                "obra_nome": obra.centro_custo_descricao,
                "codigo": obra.centro_custo_codigo
            }
            for obra in obras
        ]

    @staticmethod
    def obter_resumo_obra(db: Session, centro_custo_id: str) -> ObraResumoSchema:
        """Retorna resumo financeiro de uma obra"""
        transacoes = db.query(CaixaTransacao).filter(
            CaixaTransacao.centro_custo_id == centro_custo_id
        ).all()

        obra = db.query(CentroCusto).filter(
            CentroCusto.centro_custo_id == centro_custo_id
        ).first()

        total_receitas = Decimal(0)
        total_despesas = Decimal(0)

        for transacao in transacoes:
            valor = Decimal(str(transacao.caixa_valor_documento))
            if valor > 0:
                total_receitas += valor
            else:
                total_despesas += abs(valor)

        return ObraResumoSchema(
            obra_nome=obra.centro_custo_descricao if obra else "",
            centro_custo_id=centro_custo_id,
            total_receitas=total_receitas,
            total_despesas=total_despesas,
            saldo=total_receitas - total_despesas,
            transacoes_count=len(transacoes)
        )

    @staticmethod
    def calcular_dre(
        db: Session,
        centro_custo_id: str,
        data_inicio: Optional[datetime] = None,
        data_fim: Optional[datetime] = None
    ) -> DRECompletoSchema:
        """Calcula DRE completa para uma obra em um período"""

        query = db.query(CaixaTransacao).join(
            PlanoConta, CaixaTransacao.plano_conta_id == PlanoConta.plano_conta_id
        ).filter(CaixaTransacao.centro_custo_id == centro_custo_id)

        if data_inicio:
            query = query.filter(CaixaTransacao.caixa_data_emissao >= data_inicio)
        if data_fim:
            query = query.filter(CaixaTransacao.caixa_data_emissao <= data_fim)

        transacoes = query.all()

        obra = db.query(CentroCusto).filter(
            CentroCusto.centro_custo_id == centro_custo_id
        ).first()

        # Agrupar por grupo principal
        grupos_dados = {}
        for transacao in transacoes:
            grupo = transacao.plano_conta.grupo_principal or "Outros"
            valor = Decimal(str(transacao.caixa_valor_documento))

            if grupo not in grupos_dados:
                grupos_dados[grupo] = Decimal(0)
            grupos_dados[grupo] += valor

        # Separar em categorias DRE
        receitas = []
        custos_diretos = []
        despesas_operacionais = []

        for grupo, valor in grupos_dados.items():
            if "receita" in grupo.lower():
                receitas.append(DREResultadoSchema(grupo_principal=grupo, valor=valor))
            elif "custo" in grupo.lower() or "cpm" in grupo.lower():
                custos_diretos.append(DREResultadoSchema(grupo_principal=grupo, valor=abs(valor)))
            else:
                despesas_operacionais.append(DREResultadoSchema(grupo_principal=grupo, valor=abs(valor)))

        total_receitas = sum(r.valor for r in receitas)
        total_custos = sum(c.valor for c in custos_diretos)
        total_despesas = sum(d.valor for d in despesas_operacionais)

        lucro_bruto = total_receitas - total_custos
        resultado_operacional = lucro_bruto - total_despesas
        resultado_liquido = resultado_operacional

        periodo = f"{data_inicio.strftime('%m/%Y') if data_inicio else 'Todos'} a {data_fim.strftime('%m/%Y') if data_fim else 'Todos'}"

        return DRECompletoSchema(
            obra_nome=obra.centro_custo_descricao if obra else "",
            centro_custo_id=centro_custo_id,
            periodo=periodo,
            receitas=receitas,
            custos_diretos=custos_diretos,
            despesas_operacionais=despesas_operacionais,
            lucro_bruto=lucro_bruto,
            resultado_operacional=resultado_operacional,
            resultado_liquido=resultado_liquido
        )

    @staticmethod
    def comparar_obras(db: Session) -> List[Dict]:
        """Compara resumo financeiro de todas as obras"""
        obras = db.query(CentroCusto).all()
        comparacao = []

        for obra in obras:
            resumo = AnalisesService.obter_resumo_obra(db, obra.centro_custo_id)
            comparacao.append({
                "obra_nome": resumo.obra_nome,
                "centro_custo_id": resumo.centro_custo_id,
                "total_receitas": float(resumo.total_receitas),
                "total_despesas": float(resumo.total_despesas),
                "saldo": float(resumo.saldo),
                "margem_percentual": float(
                    (resumo.saldo / resumo.total_receitas * 100)
                    if resumo.total_receitas > 0 else 0
                )
            })

        return comparacao

    @staticmethod
    def evoluir_por_periodo(
        db: Session,
        centro_custo_id: str,
        agrupamento: str = "mes"  # "mes", "trimestre", "ano"
    ) -> List[Dict]:
        """Evolução financeira por período"""
        transacoes = db.query(CaixaTransacao).filter(
            CaixaTransacao.centro_custo_id == centro_custo_id
        ).order_by(CaixaTransacao.caixa_data_emissao).all()

        evolucao = {}
        for transacao in transacoes:
            if agrupamento == "mes":
                periodo = transacao.caixa_data_emissao.strftime("%m/%Y")
            elif agrupamento == "trimestre":
                mes = transacao.caixa_data_emissao.month
                trimestre = (mes - 1) // 3 + 1
                ano = transacao.caixa_data_emissao.year
                periodo = f"Q{trimestre}/{ano}"
            else:
                periodo = transacao.caixa_data_emissao.strftime("%Y")

            if periodo not in evolucao:
                evolucao[periodo] = {"receitas": Decimal(0), "despesas": Decimal(0)}

            valor = Decimal(str(transacao.caixa_valor_documento))
            if valor > 0:
                evolucao[periodo]["receitas"] += valor
            else:
                evolucao[periodo]["despesas"] += abs(valor)

        return [
            {
                "periodo": periodo,
                "receitas": float(dados["receitas"]),
                "despesas": float(dados["despesas"]),
                "saldo": float(dados["receitas"] - dados["despesas"])
            }
            for periodo, dados in sorted(evolucao.items())
        ]
