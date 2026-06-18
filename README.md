# BI Obras - Sistema de Controle de Despesas de Obras

Um Business Intelligence completo para gerenciamento e análise de despesas em múltiplas obras, com importação de dados via CSV/Excel e análises detalhadas incluindo DRE (Demonstração de Resultado do Exercício).

## 🚀 Funcionalidades

- **Importação de Dados**: Upload de arquivos CSV/Excel para:
  - Centros de Custo (Obras)
  - Plano de Contas
  - Transações de Caixa/Banco

- **Dashboard**: Visão geral com:
  - Resumo financeiro geral
  - Listagem de todas as obras
  - Comparativo de receitas e despesas

- **Análises por Obra**:
  - Resumo financeiro
  - Evolução financeira (por mês, trimestre ou ano)
  - DRE (Demonstração de Resultado do Exercício)
  - Gráficos interativos

- **Comparativo**: Análise comparativa entre obras
  - Receitas vs Despesas
  - Margem de lucro
  - Tendências

## 📋 Estrutura de Dados

### Caixa/Banco (Transações)
```
caixa_data_emissao: Data (ex: 25/12/2024)
centro_custo_id: Chave (ex: CC-01)
centro_custo_descricao: Texto - OBRA (ex: Obra Centro)
plano_conta_id: Chave (ex: 42)
plano_conta_codigo: Texto (ex: 3.1.02)
plano_conta_descricao: Texto (ex: Aluguel)
caixa_id: Chave (ex: CX-01)
caixa_descricao: Texto (ex: Conta Corrente BB)
caixa_valor_documento: Decimal (ex: -1500,00 / 5000,00)
moeda_id: Número (1, 2, 3)
moeda_sigla: Texto (R$, USD, EUR)
```

### Centro de Custo
```
centro_custo_id: Chave Primária
centro_custo_codigo: Código único
centro_custo_descricao: Nome da Obra
```

### Plano de Contas
```
plano_conta_id: Chave Primária
plano_conta_codigo: Código hierárquico (3.1.02)
plano_conta_descricao: Nome da conta
```

## 🛠️ Tecnologias

### Backend
- **Python 3.11** com FastAPI
- **SQLAlchemy** para ORM
- **PostgreSQL** para banco de dados
- **Pandas** para processamento de dados
- **Uvicorn** como servidor ASGI

### Frontend
- **React 18** com hooks
- **React Router** para navegação
- **Recharts** para gráficos
- **TailwindCSS** para estilos
- **Lucide React** para ícones
- **Axios** para requisições HTTP

### DevOps
- **Docker** & **Docker Compose** para containerização

## 📦 Instalação e Execução

### Opção 1: Com Docker (Recomendado)

#### Pré-requisitos
- Docker e Docker Compose instalados

#### Passos
1. Clone ou entre no diretório do projeto:
```bash
cd d:/bi-obras
```

2. Crie arquivo `.env` no backend (opcional):
```bash
cp backend/.env.example backend/.env
```

3. Crie arquivo `.env` no frontend (opcional):
```bash
cp frontend/.env.example frontend/.env
```

4. Inicie os containers:
```bash
docker-compose up --build
```

5. Acesse a aplicação:
   - Frontend: http://localhost:3000
   - Backend (API): http://localhost:8000
   - API Docs: http://localhost:8000/docs

### Opção 2: Execução Local

#### Backend

1. Instale as dependências:
```bash
cd backend
pip install -r requirements.txt
```

2. Configure o banco de dados:
```bash
# Crie um banco PostgreSQL local ou ajuste DATABASE_URL
# Padrão: postgresql://bi_user:bi_password_secure@localhost:5432/bi_obras
```

3. Execute a aplicação:
```bash
python main.py
# ou
uvicorn main:app --reload
```

#### Frontend

1. Instale as dependências:
```bash
cd frontend
npm install
```

2. Inicie o servidor de desenvolvimento:
```bash
npm start
```

## 🎯 Como Usar

### 1. Preparar os Arquivos

Crie 3 arquivos CSV ou Excel com a estrutura conforme descrito em "Estrutura de Dados".

**Exemplo de centro_custo.csv:**
```
centro_custo_id,centro_custo_codigo,centro_custo_descricao
CC-001,CC001,Obra Prédio A
CC-002,CC002,Obra Prédio B
CC-003,CC003,Obra Infraestrutura
```

**Exemplo de plano_conta.csv:**
```
plano_conta_id,plano_conta_codigo,plano_conta_descricao
1,1,Receitas
11,1.1,Receitas Operacionais
2,2,Custos
21,2.1,Custos Diretos
3,3,Despesas
31,3.1,Despesas Operacionais
```

**Exemplo de caixa.csv:**
```
caixa_data_emissao,centro_custo_id,centro_custo_descricao,plano_conta_id,plano_conta_codigo,plano_conta_descricao,caixa_id,caixa_descricao,caixa_valor_documento,moeda_id,moeda_sigla
25/12/2024,CC-001,Obra Prédio A,1,1,Receitas,CX-01,Conta Corrente BB,5000.00,1,R$
26/12/2024,CC-001,Obra Prédio A,21,2.1,Custos Diretos,CX-01,Conta Corrente BB,-1500.00,1,R$
```

### 2. Importar Dados

1. Acesse: http://localhost:3000/importacao
2. Selecione e importe os 3 arquivos na ordem:
   - Centros de Custo
   - Plano de Contas
   - Transações de Caixa

### 3. Visualizar Dashboards

- **Dashboard**: Visão geral de todas as obras
- **Obra**: Detalhes e evolução de uma obra específica
- **DRE**: Demonstração de Resultado da Exercício
- **Comparativo**: Análise comparativa entre obras

## 📊 API Endpoints

### Obras
```
GET /api/obras                      # Listar todas as obras
GET /api/obras/{id}/resumo          # Resumo financeiro da obra
GET /api/obras/{id}/dre             # DRE da obra
GET /api/obras/{id}/evolucao        # Evolução financeira
GET /api/obras/comparativo          # Comparativo entre obras
```

### Importação
```
POST /api/import/centro-custo       # Importar centros de custo
POST /api/import/plano-conta        # Importar plano de contas
POST /api/import/caixa              # Importar transações
GET  /api/importacao/logs           # Histórico de importações
```

### Dados
```
GET /api/transacoes                 # Listar transações
GET /api/centros-custo              # Listar centros de custo
GET /api/planos-conta               # Listar planos de conta
```

## 📈 Cálculos DRE

A DRE é calculada automaticamente com base no plano de contas:

```
Receitas (grupo_principal contém "receita")
  (-) Custos Diretos (grupo_principal contém "custo" ou "cpm")
  (=) Lucro Bruto
  (-) Despesas Operacionais (demais grupos)
  (=) Resultado Operacional
  (=) Resultado Líquido
```

## 🔍 Troubleshooting

### Conexão com banco de dados
```
Erro: could not connect to server
Solução: Verifique se PostgreSQL está rodando e as credenciais estão corretas
```

### Porta 5432 já em uso
```
Erro: bind: address already in use
Solução: 
- Mude a porta no docker-compose.yml: "5433:5432"
- Ou pare o serviço que está usando a porta
```

### Frontend não conecta com API
```
Erro: Failed to fetch from API
Solução: 
- Verifique se backend está rodando em http://localhost:8000
- Ajuste REACT_APP_API_URL no arquivo .env do frontend
```

## 📝 Estrutura de Pastas

```
bi-obras/
├── backend/
│   ├── database.py          # Configuração do banco
│   ├── models.py            # Modelos SQLAlchemy
│   ├── schemas.py           # Schemas Pydantic
│   ├── services.py          # Lógica de análises
│   ├── import_service.py    # Serviço de importação
│   ├── main.py              # Aplicação FastAPI
│   ├── requirements.txt      # Dependências Python
│   ├── Dockerfile           # Container backend
│   └── .env.example         # Variáveis de ambiente
├── frontend/
│   ├── public/
│   │   └── index.html       # HTML principal
│   ├── src/
│   │   ├── components/      # Componentes React
│   │   ├── pages/           # Páginas da aplicação
│   │   ├── services/        # Serviços (API)
│   │   ├── App.js           # Componente principal
│   │   └── index.js         # Ponto de entrada
│   ├── package.json         # Dependências Node
│   ├── Dockerfile           # Container frontend
│   ├── tailwind.config.js   # Configuração Tailwind
│   └── .env.example         # Variáveis de ambiente
├── docker-compose.yml       # Orquestração containers
└── README.md                # Este arquivo
```

## 🤝 Contribuição

Para melhorias e sugestões, abra uma issue ou PR.

## 📄 Licença

Projeto de código aberto. Sinta-se livre para usar e modificar.

---

**Desenvolvido com ❤️ para melhorar o controle de despesas em obras**
