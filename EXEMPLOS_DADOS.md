# Exemplos de Dados para Importação

## Como usar esses exemplos

1. Copie o conteúdo de cada seção
2. Cole em um editor de texto (VSCode, Notepad++)
3. Salve como `.csv` ou importe em Excel
4. Importe via http://localhost:3000/importacao

---

## Arquivo: centro_custo.csv

```csv
centro_custo_id,centro_custo_codigo,centro_custo_descricao
CC-001,CC001,Obra Prédio Residencial A
CC-002,CC002,Obra Prédio Comercial B
CC-003,CC003,Obra Infraestrutura Rodovia
CC-004,CC004,Obra Reforma Fachada
```

---

## Arquivo: plano_conta.csv

```csv
plano_conta_id,plano_conta_codigo,plano_conta_descricao
1,1,Receitas
11,1.1,Receitas Operacionais
12,1.2,Receitas de Aluguel
2,2,Custos Diretos
21,2.1,Custos de Mão de Obra
22,2.2,Custos de Materiais
23,2.3,Custos de Subcontratados
3,3,Despesas Operacionais
31,3.1,Aluguel Escritório
32,3.2,Energia
33,3.3,Água
34,3.4,Comunicação
35,3.5,Transportes
36,3.6,Consultoria
37,3.7,Licenças e Taxas
```

---

## Arquivo: caixa.csv

```csv
caixa_data_emissao,centro_custo_id,centro_custo_descricao,plano_conta_id,plano_conta_codigo,plano_conta_descricao,caixa_id,caixa_descricao,caixa_valor_documento,moeda_id,moeda_sigla
01/01/2024,CC-001,Obra Prédio Residencial A,11,1.1,Receitas Operacionais,CX-01,Conta Corrente Banco do Brasil,50000.00,1,R$
05/01/2024,CC-001,Obra Prédio Residencial A,21,2.1,Custos de Mão de Obra,CX-01,Conta Corrente Banco do Brasil,-15000.00,1,R$
05/01/2024,CC-001,Obra Prédio Residencial A,22,2.2,Custos de Materiais,CX-01,Conta Corrente Banco do Brasil,-8500.00,1,R$
08/01/2024,CC-001,Obra Prédio Residencial A,31,3.1,Aluguel Escritório,CX-01,Conta Corrente Banco do Brasil,-2000.00,1,R$
10/01/2024,CC-001,Obra Prédio Residencial A,32,3.2,Energia,CX-01,Conta Corrente Banco do Brasil,-1200.00,1,R$
15/01/2024,CC-001,Obra Prédio Residencial A,23,2.3,Custos de Subcontratados,CX-01,Conta Corrente Banco do Brasil,-5000.00,1,R$
20/01/2024,CC-001,Obra Prédio Residencial A,11,1.1,Receitas Operacionais,CX-01,Conta Corrente Banco do Brasil,30000.00,1,R$
25/01/2024,CC-001,Obra Prédio Residencial A,34,3.4,Comunicação,CX-01,Conta Corrente Banco do Brasil,-800.00,1,R$
02/02/2024,CC-001,Obra Prédio Residencial A,21,2.1,Custos de Mão de Obra,CX-01,Conta Corrente Banco do Brasil,-16000.00,1,R$
05/02/2024,CC-002,Obra Prédio Comercial B,11,1.1,Receitas Operacionais,CX-02,Conta Poupança Banco do Brasil,45000.00,1,R$
08/02/2024,CC-002,Obra Prédio Comercial B,21,2.1,Custos de Mão de Obra,CX-02,Conta Poupança Banco do Brasil,-12000.00,1,R$
10/02/2024,CC-002,Obra Prédio Comercial B,22,2.2,Custos de Materiais,CX-02,Conta Poupança Banco do Brasil,-7000.00,1,R$
15/02/2024,CC-002,Obra Prédio Comercial B,31,3.1,Aluguel Escritório,CX-02,Conta Poupança Banco do Brasil,-2000.00,1,R$
20/02/2024,CC-002,Obra Prédio Comercial B,23,2.3,Custos de Subcontratados,CX-02,Conta Poupança Banco do Brasil,-4500.00,1,R$
01/02/2024,CC-003,Obra Infraestrutura Rodovia,11,1.1,Receitas Operacionais,CX-03,Conta Governo Federal,120000.00,1,R$
08/02/2024,CC-003,Obra Infraestrutura Rodovia,21,2.1,Custos de Mão de Obra,CX-03,Conta Governo Federal,-40000.00,1,R$
12/02/2024,CC-003,Obra Infraestrutura Rodovia,22,2.2,Custos de Materiais,CX-03,Conta Governo Federal,-35000.00,1,R$
15/02/2024,CC-003,Obra Infraestrutura Rodovia,23,2.3,Custos de Subcontratados,CX-03,Conta Governo Federal,-15000.00,1,R$
20/02/2024,CC-003,Obra Infraestrutura Rodovia,36,3.6,Consultoria,CX-03,Conta Governo Federal,-5000.00,1,R$
22/02/2024,CC-003,Obra Infraestrutura Rodovia,37,3.7,Licenças e Taxas,CX-03,Conta Governo Federal,-3000.00,1,R$
01/03/2024,CC-004,Obra Reforma Fachada,11,1.1,Receitas Operacionais,CX-01,Conta Corrente Banco do Brasil,25000.00,1,R$
05/03/2024,CC-004,Obra Reforma Fachada,22,2.2,Custos de Materiais,CX-01,Conta Corrente Banco do Brasil,-12000.00,1,R$
08/03/2024,CC-004,Obra Reforma Fachada,21,2.1,Custos de Mão de Obra,CX-01,Conta Corrente Banco do Brasil,-8000.00,1,R$
10/03/2024,CC-004,Obra Reforma Fachada,31,3.1,Aluguel Escritório,CX-01,Conta Corrente Banco do Brasil,-2000.00,1,R$
```

---

## Passo a passo para importar

### Via Excel
1. Crie um arquivo Excel novo
2. Na primeira aba, copie os dados de `centro_custo.csv`
3. Na segunda aba, copie os dados de `plano_conta.csv`
4. Na terceira aba, copie os dados de `caixa.csv`
5. Salve como `.xlsx`
6. Importe pelo sistema

### Via CSV
1. Crie três arquivos `.csv` diferentes
2. Nomeie como: `centro_custo.csv`, `plano_conta.csv`, `caixa.csv`
3. Importe na ordem especificada no sistema

---

## Dados da DRE Esperada

### Obra Prédio Residencial A (CC-001) - Janeiro

**Receitas**: R$ 80.000,00
- Receitas Operacionais: R$ 80.000,00

**Custos Diretos**: R$ 28.500,00
- Mão de Obra: R$ 15.000,00
- Materiais: R$ 8.500,00
- Subcontratados: R$ 5.000,00

**Lucro Bruto**: R$ 51.500,00

**Despesas Operacionais**: R$ 4.000,00
- Aluguel: R$ 2.000,00
- Energia: R$ 1.200,00
- Comunicação: R$ 800,00

**Resultado Líquido**: R$ 47.500,00

---

## Notas Importantes

- As datas podem ser alteradas conforme necessário
- Os valores estão em formato brasileiro (ponto para milhares, vírgula para decimais)
- O sistema converterá automaticamente se estiverem em formato diferente
- Você pode adicionar mais transações conforme necessário
- A importação é idempotente: importar o mesmo arquivo múltiplas vezes não cria duplicatas (atualiza registros existentes)

---

## Estrutura Contábil Usada

```
1 - Receitas
  1.1 - Receitas Operacionais
  1.2 - Receitas de Aluguel

2 - Custos Diretos (CPV)
  2.1 - Custos de Mão de Obra
  2.2 - Custos de Materiais
  2.3 - Custos de Subcontratados

3 - Despesas Operacionais
  3.1 - Aluguel Escritório
  3.2 - Energia
  3.3 - Água
  3.4 - Comunicação
  3.5 - Transportes
  3.6 - Consultoria
  3.7 - Licenças e Taxas
```

---

**Pronto para importar! Boa análise! 📊**
