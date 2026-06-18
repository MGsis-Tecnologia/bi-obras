from sqlalchemy import Column, Integer, String, Numeric, DateTime, ForeignKey, Text
from sqlalchemy.orm import relationship
from datetime import datetime
from database import Base


class Moeda(Base):
    __tablename__ = "moeda"

    moeda_id = Column(Integer, primary_key=True)
    moeda_sigla = Column(String(10), unique=True, nullable=False)
    moeda_descricao = Column(String(100))

    transacoes = relationship("CaixaTransacao", back_populates="moeda")


class CentroCusto(Base):
    __tablename__ = "centro_custo"

    centro_custo_id = Column(String(50), primary_key=True)
    centro_custo_codigo = Column(String(50), nullable=False)
    centro_custo_descricao = Column(String(255), nullable=False)  # OBRA
    centro_custo_inativo = Column(Integer, default=0)  # 0=ativo, 1=inativo
    centro_custo_nivel = Column(Integer, default=1)  # Nível hierárquico

    transacoes = relationship("CaixaTransacao", back_populates="centro_custo")


class PlanoConta(Base):
    __tablename__ = "plano_conta"

    plano_conta_id = Column(Integer, primary_key=True)
    plano_conta_codigo = Column(String(20), unique=True, nullable=False)
    plano_conta_descricao = Column(String(255), nullable=False)
    tipo_movimentacao = Column(String(20), default="DEBITO")  # DEBITO ou CREDITO
    grupo_principal = Column(String(100))  # Ex: "Receitas", "Custos Diretos", etc

    transacoes = relationship("CaixaTransacao", back_populates="plano_conta")


class Caixa(Base):
    __tablename__ = "caixa"

    caixa_id = Column(String(50), primary_key=True)
    caixa_descricao = Column(String(255), nullable=False)
    caixa_tipo = Column(String(50))  # "BANCO", "CAIXA", etc

    transacoes = relationship("CaixaTransacao", back_populates="caixa")


class CaixaTransacao(Base):
    __tablename__ = "caixa_transacao"

    id = Column(Integer, primary_key=True)
    caixa_data_emissao = Column(DateTime, nullable=False, index=True)
    centro_custo_id = Column(String(50), ForeignKey("centro_custo.centro_custo_id"), index=True)
    plano_conta_id = Column(Integer, ForeignKey("plano_conta.plano_conta_id"), nullable=False)
    caixa_id = Column(String(50), ForeignKey("caixa.caixa_id"), nullable=False)
    caixa_valor_documento = Column(Numeric(15, 2), nullable=False)
    moeda_id = Column(Integer, ForeignKey("moeda.moeda_id"), nullable=False)
    descricao = Column(Text)
    data_criacao = Column(DateTime, default=datetime.utcnow)
    data_atualizacao = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    centro_custo = relationship("CentroCusto", back_populates="transacoes")
    plano_conta = relationship("PlanoConta", back_populates="transacoes")
    caixa = relationship("Caixa", back_populates="transacoes")
    moeda = relationship("Moeda", back_populates="transacoes")


class ImportacaoLog(Base):
    __tablename__ = "importacao_log"

    id = Column(Integer, primary_key=True)
    arquivo_nome = Column(String(255), nullable=False)
    tipo_arquivo = Column(String(20))  # "CAIXA", "CENTRO_CUSTO", "PLANO_CONTA"
    data_importacao = Column(DateTime, default=datetime.utcnow)
    total_registros = Column(Integer)
    registros_importados = Column(Integer)
    registros_erro = Column(Integer)
    status = Column(String(20))  # "SUCESSO", "ERRO", "PARCIAL"
    mensagem_erro = Column(Text)
