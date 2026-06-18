# Guia de Importação - BI Obras

## 📋 Ordem de Importação

**IMPORTANTE: Importe nesta ordem:**

1. ✅ **Centro de Custo** (Obras)
2. ✅ **Plano de Contas** (Classificação contábil)
3. ✅ **Caixa** (Transações) ← Este é o último!

---

## 📁 Formato dos Arquivos

### 1️⃣ Centro de Custo (centro_custo.csv)

```csv
centro_custo_id,centro_custo_codigo,centro_custo_descricao
CC-001,CC001,Obra Prédio Residencial A
CC-002,CC002,Obra Prédio Comercial B
CC-003,CC003,Obra Infraestrutura
```

**Colunas:**
- `centro_custo_id`: Identificador único (ex: CC-001)
- `centro_custo_codigo`: Código (ex: CC001)
- `centro_custo_descricao`: Nome da obra (ex: Obra Prédio A)

---

### 2️⃣ Plano de Contas (plano_conta.csv)

```csv
plano_conta_id,plano_conta_codigo,plano_conta_descricao
1,1,Receitas
11,1.1,Receitas Operacionais
2,2,Custos Diretos
21,2.1,Custos de Mão de Obra
22,2.2,Custos de Materiais
3,3,Despesas Operacionais
31,3.1,Aluguel Escritório
32,3.2,Energia
```

**Colunas:**
- `plano_conta_id`: Número único e sequencial (ex: 1, 2, 3...)
- `plano_conta_codigo`: Código hierárquico (ex: 3.1.02)
- `plano_conta_descricao`: Nome da conta (ex: Aluguel)

**⚠️ IMPORTANTE:**
- `plano_conta_id` **DEVE SER NÚMERO INTEIRO** (1, 2, 3, não "CC-1")
- Cada ID deve ser único

---

### 3️⃣ Caixa/Banco (caixa.csv) ← ESTE TEM MAIS COLUNAS

```csv
caixa_data_emissao,centro_custo_id,centro_custo_descricao,plano_conta_id,plano_conta_codigo,plano_conta_descricao,caixa_id,caixa_descricao,caixa_valor_documento,moeda_id,moeda_sigla
01/01/2024,CC-001,Obra Prédio Residencial A,11,1.1,Receitas Operacionais,CX-01,Conta Corrente BB,50000.00,1,R$
05/01/2024,CC-001,Obra Prédio Residencial A,21,2.1,Custos de Mão de Obra,CX-01,Conta Corrente BB,-15000.00,1,R$
08/01/2024,CC-001,Obra Prédio Residencial A,31,3.1,Aluguel Escritório,CX-01,Conta Corrente BB,-2000.00,1,R$
```

**Colunas Obrigatórias:**
- `caixa_data_emissao`: Data (formato: **DD/MM/YYYY** ou YYYY-MM-DD)
- `plano_conta_id`: **NÚMERO INTEIRO** que existe em "Plano de Contas"
- `caixa_id`: Identificador da conta/caixa (ex: CX-01)
- `caixa_valor_documento`: Valor numérico (positivo=entrada, negativo=saída)
- `moeda_id`: **NÚMERO INTEIRO** (1, 2, 3, etc)

**Colunas Opcionais:**
- `centro_custo_id`: ID da obra (pode deixar em branco se não aplica)
- `centro_custo_descricao`: Nome da obra
- `plano_conta_codigo`: Código da conta
- `plano_conta_descricao`: Descrição da conta
- `caixa_descricao`: Nome do banco/caixa
- `moeda_sigla`: Símbolo da moeda (R$, USD, EUR, etc)

---

## ⚠️ Erros Comuns e Soluções

### ❌ "plano_conta_id é obrigatório"
**Problema:** Coluna vazia ou faltando
**Solução:** Preencha todos os valores com números inteiros

### ❌ "Data inválida"
**Problema:** Data em formato errado
**Soluções:**
- Use: `DD/MM/YYYY` (ex: 01/01/2024)
- Ou: `YYYY-MM-DD` (ex: 2024-01-01)
- NÃO use: `01-01-2024` ou `01.01.2024`

### ❌ "Valor inválido"
**Problema:** Valor com caractere inválido
**Soluções:**
- Use ponto: `1500.50` ✓
- Ou vírgula: `1500,50` ✓
- NÃO use: `R$ 1500.50` ou `1.500,50`
- Para negativos: `-1500.50` ✓

### ❌ "Linha X: Valor não encontrado"
**Problema:** `plano_conta_id` não existe na tabela de Plano de Contas
**Solução:** 
1. Verifique se importou Plano de Contas ANTES do Caixa
2. Use IDs que existem em Plano de Contas

### ❌ Importa mas não aparece no Dashboard
**Problema:** Arquivo importado mas sem dados
**Soluções:**
1. Verifique se a importação teve erros (veja "Histórico de Importações")
2. Alguns registros podem ter falhado
3. Veja a coluna "Erros" no histórico

---

## ✅ Passo a Passo Correto

### No Excel:

1. **Abra Excel**

2. **Crie 3 abas:**
   - Aba 1: centro_custo
   - Aba 2: plano_conta
   - Aba 3: caixa

3. **Aba 1 - Centro de Custo:**
   ```
   A1: centro_custo_id    | B1: centro_custo_codigo | C1: centro_custo_descricao
   A2: CC-001             | B2: CC001               | C2: Obra Prédio A
   A3: CC-002             | B3: CC002               | C3: Obra Prédio B
   ```

4. **Aba 2 - Plano de Contas:**
   ```
   A1: plano_conta_id | B1: plano_conta_codigo | C1: plano_conta_descricao
   A2: 1              | B2: 1                  | C2: Receitas
   A3: 11             | B3: 1.1                | C3: Receitas Operacionais
   A4: 2              | B4: 2                  | C4: Custos Diretos
   ```

5. **Aba 3 - Caixa:**
   ```
   A1: caixa_data_emissao | B1: centro_custo_id | C1: plano_conta_id | ... (resto das colunas)
   A2: 01/01/2024         | B2: CC-001          | C2: 11             | ...
   A3: 05/01/2024         | B3: CC-001          | C3: 21             | ...
   ```

6. **Salve como:**
   - `centro_custo.csv` (ou deixar .xlsx)
   - `plano_conta.csv` (ou deixar .xlsx)
   - `caixa.csv` (ou deixar .xlsx)

### No Sistema (http://localhost:3000):

1. **Clique em "Importar"**

2. **ORDEM CORRETA:**
   - [ ] 1º: Upload "centro_custo.csv" → Clique "Importar"
   - [ ] 2º: Upload "plano_conta.csv" → Clique "Importar"
   - [ ] 3º: Upload "caixa.csv" → Clique "Importar" ← **ESTE PODE DAR ERRO**

3. **Se der erro no Caixa:**
   - Verifique a mensagem no "Histórico de Importações"
   - Corrija o arquivo
   - Tente novamente

4. **Se sucesso:**
   - Vá para "Dashboard"
   - Veja seus dados! 📊

---

## 📊 Teste com Dados de Exemplo

Abra `EXEMPLOS_DADOS.md` para dados prontos!

---

## 🆘 Ainda com problemas?

1. Verifique o "Histórico de Importações"
2. Copie a mensagem de erro
3. Consulte a seção "Erros Comuns" acima
4. Se persistir, contact o desenvolvedor

---

**Bom trabalho! 🚀**
