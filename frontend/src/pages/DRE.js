import React, { useState, useEffect } from 'react';
import { useParams, Link } from 'react-router-dom';
import { apiService } from '../services/api';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer, PieChart, Pie, Cell } from 'recharts';

function DRE() {
  const { id } = useParams();
  const [dre, setDre] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [dataInicio, setDataInicio] = useState('');
  const [dataFim, setDataFim] = useState('');

  useEffect(() => {
    const fetchDRE = async () => {
      try {
        setLoading(true);
        const response = await apiService.obterDREObra(id, dataInicio, dataFim);
        setDre(response.data);
      } catch (err) {
        setError('Erro ao carregar DRE');
        console.error(err);
      } finally {
        setLoading(false);
      }
    };

    fetchDRE();
  }, [id, dataInicio, dataFim]);

  const handleFiltrar = () => {
    // Recarregar dados com novo filtro
  };

  if (loading) {
    return (
      <div className="flex items-center justify-center h-screen">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-600 mx-auto mb-4"></div>
          <p className="text-gray-600">Carregando DRE...</p>
        </div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="bg-red-50 border border-red-200 rounded-lg p-4 text-red-700">
        {error}
      </div>
    );
  }

  const COLORS = ['#3b82f6', '#10b981', '#f59e0b', '#ef4444', '#8b5cf6'];

  return (
    <div>
      <div className="mb-8">
        <Link to={`/obra/${id}`} className="text-blue-600 hover:text-blue-900 mb-4 block">
          ← Voltar
        </Link>
        <h1 className="text-3xl font-bold text-gray-900 mb-2">{dre?.obra_nome}</h1>
        <p className="text-gray-600">Demonstração de Resultado do Exercício - {dre?.periodo}</p>
      </div>

      {/* Filtros de Data */}
      <div className="bg-white rounded-lg shadow p-6 mb-8">
        <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">
              Data Inicial
            </label>
            <input
              type="date"
              value={dataInicio}
              onChange={(e) => setDataInicio(e.target.value)}
              className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
            />
          </div>
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">
              Data Final
            </label>
            <input
              type="date"
              value={dataFim}
              onChange={(e) => setDataFim(e.target.value)}
              className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
            />
          </div>
          <div className="flex items-end">
            <button
              onClick={handleFiltrar}
              className="w-full bg-blue-600 text-white px-4 py-2 rounded-lg hover:bg-blue-700 transition"
            >
              Filtrar
            </button>
          </div>
        </div>
      </div>

      {/* Demonstração de Resultado */}
      <div className="bg-white rounded-lg shadow p-6 mb-8">
        <h2 className="text-xl font-bold text-gray-900 mb-6">Demonstração de Resultado do Exercício</h2>

        <div className="space-y-6">
          {/* Receitas */}
          <div>
            <h3 className="text-lg font-semibold text-green-700 mb-3">Receitas</h3>
            <div className="space-y-2 mb-3">
              {dre?.receitas && dre.receitas.length > 0 ? (
                dre.receitas.map((item, idx) => (
                  <div key={idx} className="flex justify-between px-4 py-2 bg-green-50 rounded">
                    <span className="text-gray-700">{item.grupo_principal}</span>
                    <span className="font-medium text-green-700">
                      R$ {parseFloat(item.valor).toLocaleString('pt-BR', { minimumFractionDigits: 2 })}
                    </span>
                  </div>
                ))
              ) : (
                <p className="text-gray-500">Nenhuma receita registrada</p>
              )}
            </div>
            <div className="flex justify-between px-4 py-2 bg-green-100 rounded font-bold">
              <span>Total de Receitas</span>
              <span className="text-green-700">
                R$ {parseFloat(dre?.receitas?.reduce((sum, r) => sum + parseFloat(r.valor), 0) || 0).toLocaleString('pt-BR', { minimumFractionDigits: 2 })}
              </span>
            </div>
          </div>

          {/* Custos Diretos */}
          <div>
            <h3 className="text-lg font-semibold text-amber-700 mb-3">(-) Custos Diretos</h3>
            <div className="space-y-2 mb-3">
              {dre?.custos_diretos && dre.custos_diretos.length > 0 ? (
                dre.custos_diretos.map((item, idx) => (
                  <div key={idx} className="flex justify-between px-4 py-2 bg-amber-50 rounded">
                    <span className="text-gray-700">{item.grupo_principal}</span>
                    <span className="font-medium text-amber-700">
                      R$ {parseFloat(item.valor).toLocaleString('pt-BR', { minimumFractionDigits: 2 })}
                    </span>
                  </div>
                ))
              ) : (
                <p className="text-gray-500">Nenhum custo direto registrado</p>
              )}
            </div>
            <div className="flex justify-between px-4 py-2 bg-amber-100 rounded font-bold">
              <span>Total de Custos</span>
              <span className="text-amber-700">
                R$ {parseFloat(dre?.custos_diretos?.reduce((sum, c) => sum + parseFloat(c.valor), 0) || 0).toLocaleString('pt-BR', { minimumFractionDigits: 2 })}
              </span>
            </div>
          </div>

          {/* Lucro Bruto */}
          <div className="flex justify-between px-4 py-3 bg-blue-100 rounded font-bold text-lg">
            <span className="text-blue-900">(=) Lucro Bruto</span>
            <span className="text-blue-700">
              R$ {parseFloat(dre?.lucro_bruto || 0).toLocaleString('pt-BR', { minimumFractionDigits: 2 })}
            </span>
          </div>

          {/* Despesas Operacionais */}
          <div>
            <h3 className="text-lg font-semibold text-red-700 mb-3">(-) Despesas Operacionais</h3>
            <div className="space-y-2 mb-3">
              {dre?.despesas_operacionais && dre.despesas_operacionais.length > 0 ? (
                dre.despesas_operacionais.map((item, idx) => (
                  <div key={idx} className="flex justify-between px-4 py-2 bg-red-50 rounded">
                    <span className="text-gray-700">{item.grupo_principal}</span>
                    <span className="font-medium text-red-700">
                      R$ {parseFloat(item.valor).toLocaleString('pt-BR', { minimumFractionDigits: 2 })}
                    </span>
                  </div>
                ))
              ) : (
                <p className="text-gray-500">Nenhuma despesa operacional registrada</p>
              )}
            </div>
            <div className="flex justify-between px-4 py-2 bg-red-100 rounded font-bold">
              <span>Total de Despesas</span>
              <span className="text-red-700">
                R$ {parseFloat(dre?.despesas_operacionais?.reduce((sum, d) => sum + parseFloat(d.valor), 0) || 0).toLocaleString('pt-BR', { minimumFractionDigits: 2 })}
              </span>
            </div>
          </div>

          {/* Resultado Operacional */}
          <div className="flex justify-between px-4 py-3 bg-purple-100 rounded font-bold text-lg">
            <span className="text-purple-900">(=) Resultado Operacional</span>
            <span className="text-purple-700">
              R$ {parseFloat(dre?.resultado_operacional || 0).toLocaleString('pt-BR', { minimumFractionDigits: 2 })}
            </span>
          </div>

          {/* Resultado Líquido */}
          <div className={`flex justify-between px-4 py-3 rounded font-bold text-lg ${
            parseFloat(dre?.resultado_liquido || 0) >= 0
              ? 'bg-green-100'
              : 'bg-red-100'
          }`}>
            <span className={parseFloat(dre?.resultado_liquido || 0) >= 0 ? 'text-green-900' : 'text-red-900'}>
              (=) Resultado Líquido
            </span>
            <span className={parseFloat(dre?.resultado_liquido || 0) >= 0 ? 'text-green-700' : 'text-red-700'}>
              R$ {parseFloat(dre?.resultado_liquido || 0).toLocaleString('pt-BR', { minimumFractionDigits: 2 })}
            </span>
          </div>
        </div>
      </div>
    </div>
  );
}

export default DRE;
