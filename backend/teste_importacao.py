#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Script de teste para importacao de centro de custo"""

import pandas as pd
import sys
import io

# Forcar UTF-8
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

# Ler arquivo
try:
    arquivo = "d:/bi-obras/teste_centro_custo_simples.csv"
    print(f"\n[TEST] Lendo: {arquivo}")

    df = pd.read_csv(arquivo)

    print(f"[TEST] [OK] Arquivo lido com sucesso")
    print(f"[TEST] Colunas: {list(df.columns)}")
    print(f"[TEST] Total de linhas: {len(df)}")
    print(f"[TEST]\n{df}")

    # Validar
    colunas_obrigatorias = ['centro_custo_id', 'centro_custo_codigo', 'centro_custo_descricao']
    for col in colunas_obrigatorias:
        if col in df.columns:
            print(f"[TEST] [OK] Coluna '{col}' encontrada")
        else:
            print(f"[TEST] [ERRO] Coluna '{col}' FALTANDO")

    print(f"\n[TEST] [OK] Teste completado com sucesso!")

except Exception as e:
    print(f"[TEST] [ERRO] {str(e)}")
    import traceback
    traceback.print_exc()
    sys.exit(1)
