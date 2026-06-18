# CLAUDE.md - BI Obras

## Projeto
**BI Obras** - Business Intelligence para Controle de Despesas de Obras

Sistema web completo para gerenciamento e análise financeira de múltiplas obras, com importação de dados via CSV/Excel e cálculo automático de DRE.

## Arquitetura

### Backend (Python + FastAPI)
- **Banco de Dados**: PostgreSQL
- **ORM**: SQLAlchemy
- **API**: FastAPI com CORS habilitado
- **Processamento**: Pandas para importação e processamento
- **Porta**: 8000

**Modelos principais:**
- `Moeda`: Identificação de moedas (R$, USD, EUR)
- `CentroCusto`: Obras identificadas por descrição
- `PlanoConta`: Classificação contábil das transações
- `Caixa`: Contas bancárias/caixas
- `CaixaTransacao`: Transações financeiras (principal)
- `ImportacaoLog`: Histórico de importações

**Serviços:**
- `AnalisesService`: Cálculos de DRE, resumos, comparativos, evolução
- `ImportacaoService`: Importação de CSV/Excel

### Frontend (React + TailwindCSS)
- **Páginas**:
  - Dashboard: Visão geral de todas as obras
  - Importação: Upload de arquivos
  - Obra: Detalhes e evolução de uma obra
  - DRE: Demonstração de Resultado do Exercício
  - Comparativo: Análise entre obras

- **Componentes**: Navbar, Card, gráficos Recharts
- **Porta**: 3000

## Fluxo de Dados

```
Arquivos CSV/Excel
       ↓
ImportacaoService
       ↓
Database (PostgreSQL)
       ↓
AnalisesService
       ↓
FastAPI Endpoints
       ↓
React Frontend
       ↓
Dashboards & Gráficos
```

## Uso Principal

1. **Preparar dados** em CSV/Excel conforme layout especificado
2. **Importar** via página /importacao
3. **Visualizar** dashboards, DRE e comparativos

## Detalhes de Implementação

### Identificação de Obra
- **Chave**: `centro_custo_id`
- **Identificação**: `centro_custo_descricao` (nome da obra)
- Transações são agrupadas por centro_custo_id

### Cálculo de DRE
Baseado em `plano_conta.grupo_principal`:
- "receita" → Receitas
- "custo" ou "cpm" → Custos Diretos
- demais → Despesas Operacionais

Fórmula:
```
Receitas - Custos Diretos = Lucro Bruto
Lucro Bruto - Despesas Operacionais = Resultado Operacional
= Resultado Líquido
```

### Importação
- Valida dados antes de inserir
- Cria registros faltantes de referência automaticamente
- Registra histórico em ImportacaoLog
- Suporta CSV e Excel (xlsx, xls)

## Executar Localmente

```bash
# Docker (recomendado)
docker-compose up --build

# Manual:
# Backend
cd backend && python -m pip install -r requirements.txt && python main.py

# Frontend
cd frontend && npm install && npm start
```

Acessar: http://localhost:3000

## Padrões de Código

- **Backend**: Separação em models/schemas/services
- **Frontend**: Componentes reutilizáveis, hooks React
- **Estilos**: TailwindCSS com classes utilitárias
- **Requisições**: Axios com camada de serviço centralizada

## Variáveis de Ambiente

**Backend** (.env):
```
DATABASE_URL=postgresql://user:password@host:port/db
DEBUG=False
```

**Frontend** (.env):
```
REACT_APP_API_URL=http://localhost:8000
```

## Estrutura de Pastas

```
backend/
  ├── main.py (FastAPI app)
  ├── models.py (SQLAlchemy)
  ├── schemas.py (Pydantic)
  ├── services.py (AnalisesService)
  ├── import_service.py (ImportacaoService)
  └── database.py (conexão)

frontend/
  ├── public/index.html
  └── src/
      ├── components/ (Navbar, Card)
      ├── pages/ (Dashboard, Importacao, Obra, DRE, Comparativo)
      ├── services/ (api.js)
      └── App.js
```

## Endpoints Principais

**Análises**:
- GET `/api/obras` - Lista obras
- GET `/api/obras/{id}/resumo` - Resumo financeiro
- GET `/api/obras/{id}/dre` - DRE
- GET `/api/obras/{id}/evolucao` - Evolução por período
- GET `/api/obras/comparativo` - Comparativo entre obras

**Importação**:
- POST `/api/import/centro-custo` - Importar obras
- POST `/api/import/plano-conta` - Importar plano
- POST `/api/import/caixa` - Importar transações

## Desenvolvimento

### Adicionar nova análise
1. Criar método em `AnalisesService`
2. Criar schema em `schemas.py`
3. Adicionar rota em `main.py`
4. Criar componente/página em React

### Modificar estrutura de dados
1. Alterar `models.py`
2. Recriar banco de dados (backup antes!)
3. Atualizar importação em `import_service.py`

## Troubleshooting

- **Conexão BD**: Verifique PostgreSQL rodando
- **Porta em uso**: Mude em docker-compose.yml
- **API não responde**: Verifique backend em http://localhost:8000/health
- **Frontend branco**: Verifique REACT_APP_API_URL

---

**Última atualização**: 2026-06-18
