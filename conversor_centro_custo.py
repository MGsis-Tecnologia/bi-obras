#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Conversor de Centro de Custo
Aceita qualquer formato e converte para o correto
"""

import pandas as pd
import sys
import os

def converter(arquivo_entrada, arquivo_saida=None):
    """Converte qualquer formato de centro de custo para o correto"""

    if arquivo_saida is None:
        arquivo_saida = arquivo_entrada.replace('.csv', '_convertido.csv').replace('.xlsx', '_convertido.csv')

    print(f"\n[CONVERSOR] Lendo: {arquivo_entrada}")

    try:
        # Tentar ler arquivo
        if arquivo_entrada.endswith('.csv'):
            # Tentar diferentes encodings
            for encoding in ['utf-8', 'latin-1', 'iso-8859-1', 'cp1252']:
                try:
                    df = pd.read_csv(arquivo_entrada, encoding=encoding)
                    print(f"[CONVERSOR] Encoding: {encoding}")
                    break
                except:
                    continue
        else:
            df = pd.read_excel(arquivo_entrada)

        print(f"[CONVERSOR] Colunas originais: {list(df.columns)}")
        print(f"[CONVERSOR] Total de linhas: {len(df)}\n")
        print(df)
        print()

        # Mapear colunas flexivelmente
        colunas_mapa = {}

        # ID
        for col in df.columns:
            if 'id' in col.lower() and 'custo' in col.lower():
                colunas_mapa['centro_custo_id'] = col
                break
        if 'centro_custo_id' not in colunas_mapa and len(df.columns) > 0:
            colunas_mapa['centro_custo_id'] = df.columns[0]

        # CODIGO
        for col in df.columns:
            if 'codigo' in col.lower() and 'custo' in col.lower():
                colunas_mapa['centro_custo_codigo'] = col
                break
        if 'centro_custo_codigo' not in colunas_mapa and len(df.columns) > 1:
            colunas_mapa['centro_custo_codigo'] = df.columns[1]

        # DESCRICAO
        for col in df.columns:
            if 'descricao' in col.lower() or 'nome' in col.lower():
                colunas_mapa['centro_custo_descricao'] = col
                break
        if 'centro_custo_descricao' not in colunas_mapa and len(df.columns) > 2:
            colunas_mapa['centro_custo_descricao'] = df.columns[2]

        # INATIVO
        colunas_mapa['centro_custo_inativo'] = None
        for col in df.columns:
            if 'inativo' in col.lower():
                colunas_mapa['centro_custo_inativo'] = col
                break

        # NIVEL
        colunas_mapa['centro_custo_nivel'] = None
        for col in df.columns:
            if 'nivel' in col.lower():
                colunas_mapa['centro_custo_nivel'] = col
                break

        print(f"[CONVERSOR] Mapeamento:")
        for k, v in colunas_mapa.items():
            print(f"  {k}: {v}")
        print()

        # Criar novo dataframe
        novo_df = pd.DataFrame()

        # ID
        if colunas_mapa.get('centro_custo_id'):
            novo_df['centro_custo_id'] = df[colunas_mapa['centro_custo_id']].astype(str).str.strip()
        else:
            novo_df['centro_custo_id'] = range(1, len(df) + 1)

        # CODIGO
        if colunas_mapa.get('centro_custo_codigo'):
            novo_df['centro_custo_codigo'] = df[colunas_mapa['centro_custo_codigo']].astype(str).str.strip()
        else:
            novo_df['centro_custo_codigo'] = novo_df['centro_custo_id']

        # DESCRICAO
        if colunas_mapa.get('centro_custo_descricao'):
            novo_df['centro_custo_descricao'] = df[colunas_mapa['centro_custo_descricao']].astype(str).str.strip()
        else:
            novo_df['centro_custo_descricao'] = 'Sem descrição'

        # INATIVO
        if colunas_mapa.get('centro_custo_inativo'):
            novo_df['centro_custo_inativo'] = df[colunas_mapa['centro_custo_inativo']].fillna(0).astype(int)
        else:
            novo_df['centro_custo_inativo'] = 0

        # NIVEL
        if colunas_mapa.get('centro_custo_nivel'):
            novo_df['centro_custo_nivel'] = df[colunas_mapa['centro_custo_nivel']].fillna(1).astype(int)
        else:
            novo_df['centro_custo_nivel'] = 1

        # Salvar
        novo_df.to_csv(arquivo_saida, index=False, encoding='utf-8')

        print(f"[CONVERSOR] Novo arquivo criado: {arquivo_saida}\n")
        print(novo_df)
        print(f"\n[CONVERSOR] [OK] Conversao completa!")
        print(f"[CONVERSOR] Agora faca upload do arquivo: {arquivo_saida}")

        return arquivo_saida

    except Exception as e:
        print(f"[CONVERSOR] [ERRO] {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    # Procurar arquivo de centro de custo
    arquivos_possiveis = [
        "centro_custo.csv",
        "centro_custo.xlsx",
        "centro_custos.csv",
        "centros_custo.csv",
    ]

    arquivo_encontrado = None
    for arq in arquivos_possiveis:
        if os.path.exists(arq):
            arquivo_encontrado = arq
            break

    if arquivo_encontrado:
        print(f"\n[CONVERSOR] Arquivo encontrado: {arquivo_encontrado}")
        converter(arquivo_encontrado)
    else:
        print(f"\n[CONVERSOR] Nenhum arquivo encontrado!")
        print(f"[CONVERSOR] Procurando: {', '.join(arquivos_possiveis)}")
        sys.exit(1)
