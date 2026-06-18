# Como Iniciar o BI Obras

## ⚡ Inicialização Rápida

Criei 2 scripts para iniciar tudo facilmente:

### 1️⃣ FRONTEND (React) - ✅ Pronto
```
Duplo-clique: START_FRONTEND.bat
```
- Abre: http://localhost:3000
- Instala dependências automaticamente
- Recompila em tempo real

### 2️⃣ BACKEND (FastAPI) - ⚠️ Precisa Python
```
Duplo-clique: START_BACKEND.bat
```
- Abre: http://localhost:8000
- Docs: http://localhost:8000/docs
- ⚠️ **Precisa de Python instalado**

---

## 📦 Instalando Python (Necessário para Backend)

### Opção 1: Download Manual (Recomendado)
1. Acesse: https://www.python.org/downloads/
2. Baixe a versão **3.11 ou superior**
3. **IMPORTANTE**: Marque ✓ "Add Python to PATH"
4. Instale

### Opção 2: Microsoft Store
1. Abra Microsoft Store
2. Procure por "Python"
3. Instale a versão mais recente

### Verificar Instalação
Abra PowerShell/CMD e execute:
```
python --version
pip --version
```

---

## 🚀 Uso Recomendado

### Terminal 1: Backend
```bash
cd d:/bi-obras
START_BACKEND.bat
```
Aguarde até ver:
```
[✓] Iniciando servidor FastAPI...
[→] Acesse: http://localhost:8000
```

### Terminal 2: Frontend
```bash
cd d:/bi-obras
START_FRONTEND.bat
```
Aguarde até ver:
```
On Your Network: http://localhost:3000
```

### Navegador
1. Abra: http://localhost:3000
2. Vá para: Importar
3. Faça upload dos 3 arquivos CSV/Excel

---

## ✅ Checklist de Verificação

- [ ] Python 3.11+ instalado (`python --version`)
- [ ] Node.js 18+ instalado (`node --version`)
- [ ] Backend rodando em http://localhost:8000
- [ ] Frontend rodando em http://localhost:3000
- [ ] Portas 3000 e 8000 livres

---

## 🔧 Troubleshooting

### ❌ "Python não encontrado"
```
✓ Instale Python de python.org
✓ Marque "Add Python to PATH" na instalação
✓ Reinicie o terminal após instalar
```

### ❌ "Porta 3000 em uso"
```
Terminal:
netstat -ano | findstr :3000
taskkill /PID XXXX /F
```

### ❌ "Porta 8000 em uso"
```
Terminal:
netstat -ano | findstr :8000
taskkill /PID XXXX /F
```

### ❌ "npm: comando não encontrado"
```
✓ Instale Node.js de nodejs.org
✓ Reinicie o terminal
```

### ❌ "pip: comando não encontrado"
```
✓ Python não está no PATH
✓ Desinstale e reinstale Python
✓ Marque "Add Python to PATH"
```

---

## 📊 Próximos Passos

1. ✅ Ambos servidores rodando
2. 📁 Preparar dados (CSV/Excel)
3. 📤 Fazer upload em http://localhost:3000/importacao
4. 📈 Ver dashboards!

---

## 🎯 Estrutura de Dados para Importação

Veja `EXEMPLOS_DADOS.md` para dados de teste prontos para copiar/colar!

Precisa de:
- **centro_custo.csv** - Obras
- **plano_conta.csv** - Plano de contas
- **caixa.csv** - Transações

---

## 🆘 Ainda com problemas?

1. Consulte `QUICKSTART.md` para início rápido
2. Leia `README.md` para documentação completa
3. Verifique `CLAUDE.md` para detalhes técnicos

---

**Pronto? Execute os scripts e bom trabalho! 🚀**
