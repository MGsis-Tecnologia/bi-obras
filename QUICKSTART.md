# Quick Start - BI Obras

Comece a usar o BI Obras em 5 minutos! 🚀

## 1️⃣ Iniciar a Aplicação

### Com Docker (Mais fácil)
```bash
cd d:/bi-obras
docker-compose up --build
```

### Sem Docker (Local)
```bash
# Terminal 1: Backend
cd backend
pip install -r requirements.txt
python main.py

# Terminal 2: Frontend  
cd frontend
npm install
npm start
```

**Aguarde**: ~2-3 minutos para tudo estar pronto

---

## 2️⃣ Acessar a Aplicação

Abra no navegador:
- **Frontend**: http://localhost:3000
- **API Docs**: http://localhost:8000/docs

---

## 3️⃣ Importar Dados de Teste

### Opção A: Usar Dados de Exemplo (Recomendado)

1. Abra `EXEMPLOS_DADOS.md`
2. Copie o conteúdo de cada seção
3. Crie 3 arquivos CSV:
   - `centro_custo.csv`
   - `plano_conta.csv`
   - `caixa.csv`

4. Acesse: http://localhost:3000/importacao
5. Importe os 3 arquivos na ordem mostrada

### Opção B: Usar Seus Próprios Dados

Prepare 3 arquivos CSV seguindo a estrutura:

**centro_custo.csv:**
```
centro_custo_id,centro_custo_codigo,centro_custo_descricao
CC-001,CC001,Sua Obra 1
```

**plano_conta.csv:**
```
plano_conta_id,plano_conta_codigo,plano_conta_descricao
1,1,Receitas
2,2,Custos
3,3,Despesas
```

**caixa.csv:**
```
caixa_data_emissao,centro_custo_id,centro_custo_descricao,plano_conta_id,plano_conta_codigo,plano_conta_descricao,caixa_id,caixa_descricao,caixa_valor_documento,moeda_id,moeda_sigla
01/01/2024,CC-001,Sua Obra 1,1,1,Receitas,CX-01,Banco,10000.00,1,R$
```

---

## 4️⃣ Ver Resultados

Agora você pode:

✅ **Dashboard** (http://localhost:3000)
- Visão geral de todas as obras
- Resumo financeiro total

✅ **Obra Específica**
- Clique em "Detalhes" em qualquer obra
- Veja gráficos de evolução

✅ **DRE**
- Na página de obra, clique "Ver DRE"
- Demonstração completa de resultados

✅ **Comparativo**
- Menu principal → Comparativo
- Compare todas as obras

---

## 🐛 Problemas Comuns

### ❌ "Recusou a conexão em localhost:3000"
```
✓ Verifique se `npm start` está rodando
✓ Espere 30 segundos para compilação
✓ Abra devtools (F12) e veja logs
```

### ❌ "Failed to fetch from API"
```
✓ Verifique se backend está rodando (http://localhost:8000/health)
✓ Se está vazio? Importe os dados primeiro!
```

### ❌ "Erro ao conectar banco de dados"
```
✓ Docker: `docker ps` mostra containers rodando?
✓ Local: PostgreSQL instalado e rodando?
✓ Credenciais corretas em DATABASE_URL?
```

### ❌ "Porta 3000/8000 já em uso"
```
✓ Docker: Mude em docker-compose.yml
✓ Local: Feche outro processo ou use outra porta
```

---

## 📊 Estrutura de Dados

O sistema organiza as informações assim:

```
OBRA (centro_custo_descricao)
  ├── Receitas
  ├── Custos Diretos
  └── Despesas Operacionais
       ↓ Calcula automaticamente ↓
  DRE Completa
```

**Lembrete**: `centro_custo_id` agrupa transações por obra

---

## 🎯 Próximos Passos

1. ✅ Sistema rodando com dados
2. 📈 Explore os dashboards
3. 📊 Faça upload de seus dados reais
4. 🔍 Analise resultados por obra
5. 💼 Compare desempenho das obras

---

## 📚 Mais Informações

- **Documentação Completa**: Leia `README.md`
- **Estrutura do Projeto**: Veja `CLAUDE.md`
- **Exemplos Detalhados**: Veja `EXEMPLOS_DADOS.md`

---

## ✨ Dicas

- 💾 Importe dados periodicamente para manter atualizado
- 📅 Use filtros de data na DRE para análises por período
- 🔄 Comparativos são atualizados em tempo real
- 📱 Interface é responsiva (funciona em mobile!)

---

**Pronto? Vamos começar! 🚀**

```bash
docker-compose up --build
```

Abra http://localhost:3000 e comece a analisar suas obras!

---

**Dúvidas?** Consulte `README.md` ou `CLAUDE.md`
