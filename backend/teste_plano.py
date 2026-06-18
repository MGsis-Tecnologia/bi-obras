#!/usr/bin/env python
# -*- coding: utf-8 -*-

import requests

URL = "http://localhost:8000/api/import/plano-conta"
ARQUIVO = "C:/Users/Rogerio/Downloads/plano.csv"

print("\n[TEST] Testando Plano de Contas (v2.1)")

try:
    with open(ARQUIVO, "rb") as f:
        files = {"arquivo": f}
        response = requests.post(URL, files=files)

    resultado = response.json()
    print(f"Status: {response.status_code}")
    print(f"Sucesso: {resultado.get('sucesso')}")
    print(f"Total: {resultado.get('total')}")
    print(f"Importados: {resultado.get('importados')}")
    print(f"Erros: {resultado.get('erros')}")
    if resultado.get("mensagens"):
        print(f"\nPrimeiros 5 erros:")
        for msg in resultado["mensagens"][:5]:
            print(f"  - {msg}")
except Exception as e:
    print(f"[ERRO] {str(e)}")
    import traceback
    traceback.print_exc()
