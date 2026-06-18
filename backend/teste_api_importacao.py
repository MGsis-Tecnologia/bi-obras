#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Teste de importacao via API"""

import requests
import sys

URL = "http://localhost:8000/api/import/centro-custo"
ARQUIVO = "d:/bi-obras/teste_centro_custo_simples.csv"

print(f"\n[TEST-API] Testando importacao")
print(f"[TEST-API] URL: {URL}")
print(f"[TEST-API] Arquivo: {ARQUIVO}")

try:
    with open(ARQUIVO, 'rb') as f:
        files = {'arquivo': f}
        print(f"\n[TEST-API] Enviando arquivo...")
        response = requests.post(URL, files=files)

    print(f"\n[TEST-API] Status: {response.status_code}")
    print(f"[TEST-API] Response:")
    print(response.json())

except Exception as e:
    print(f"\n[TEST-API] [ERRO] {str(e)}")
    import traceback
    traceback.print_exc()
    sys.exit(1)
