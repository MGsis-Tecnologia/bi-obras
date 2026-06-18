import axios from 'axios';

const API_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000';

const api = axios.create({
  baseURL: API_URL,
});

export const apiService = {
  // Obras
  obterObras: () => api.get('/api/obras'),
  obterResumoObra: (id) => api.get(`/api/obras/${id}/resumo`),
  obterDREObra: (id, dataInicio, dataFim) =>
    api.get(`/api/obras/${id}/dre`, {
      params: { data_inicio: dataInicio, data_fim: dataFim },
    }),
  obterEvolucaoObra: (id, agrupamento = 'mes') =>
    api.get(`/api/obras/${id}/evolucao`, {
      params: { agrupamento },
    }),
  obterComparativoObras: () => api.get('/api/obras/comparativo'),

  // Transações
  obterTransacoes: (centrocustoId, skip = 0, limit = 100) =>
    api.get('/api/transacoes', {
      params: { centro_custo_id: centrocustoId, skip, limit },
    }),

  // Importação
  importarCentroCusto: (arquivo) => {
    const formData = new FormData();
    formData.append('arquivo', arquivo);
    return api.post('/api/import/centro-custo', formData, {
      headers: { 'Content-Type': 'multipart/form-data' },
    });
  },

  importarPlanoConta: (arquivo) => {
    const formData = new FormData();
    formData.append('arquivo', arquivo);
    return api.post('/api/import/plano-conta', formData, {
      headers: { 'Content-Type': 'multipart/form-data' },
    });
  },

  importarCaixa: (arquivo) => {
    const formData = new FormData();
    formData.append('arquivo', arquivo);
    return api.post('/api/import/caixa', formData, {
      headers: { 'Content-Type': 'multipart/form-data' },
    });
  },

  obterLogsImportacao: (skip = 0, limit = 50) =>
    api.get('/api/importacao/logs', {
      params: { skip, limit },
    }),

  // Dados mestres
  obterCentrosCusto: () => api.get('/api/centros-custo'),
  obterPlanosConta: () => api.get('/api/planos-conta'),
};

export default api;
