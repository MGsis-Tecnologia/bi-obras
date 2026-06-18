#!/usr/bin/env python
# -*- coding: utf-8 -*-

import pandas as pd

ARQUIVO_ENTRADA = "C:/Users/Rogerio/Downloads/plano.csv"
ARQUIVO_SAIDA = "C:/Users/Rogerio/Downloads/plano_convertido.csv"

print(f"\n[CONVERSOR] Lendo: {ARQUIVO_ENTRADA}")

df = pd.read_csv(ARQUIVO_ENTRADA, encoding='utf-8-sig', sep=';')

print(f"[CONVERSOR] Colunas originais: {list(df.columns)}")
print(f"[CONVERSOR] Total de linhas: {len(df)}")

# Mapear para colunas padrão
novo_df = pd.DataFrame()
novo_df['plano_conta_id'] = df.iloc[:, 0].astype(int)  # Primeira coluna
novo_df['plano_conta_codigo'] = df.iloc[:, 1].astype(str)  # Segunda coluna
novo_df['plano_conta_descricao'] = df.iloc[:, 2].astype(str)  # Terceira coluna

# Limpar descrição
novo_df['plano_conta_descricao'] = novo_df['plano_conta_descricao'].str.strip()

print(f"\n[CONVERSOR] Novo DataFrame:")
print(novo_df.head(10))

# Salvar
novo_df.to_csv(ARQUIVO_SAIDA, index=False, sep=',', encoding='utf-8')

print(f"\n[CONVERSOR] Arquivo convertido salvo em:")
print(f"  {ARQUIVO_SAIDA}")
print(f"\n[CONVERSOR] Agora faça upload deste arquivo!")
