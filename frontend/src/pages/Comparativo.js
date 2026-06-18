import React, { useState, useEffect } from 'react';
import { apiService } from '../services/api';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer } from 'recharts';

function Comparativo() {
  const [comparacao, setComparacao] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    const fetchComparacao = async () => {
      try {
        setLoading(true);
        const response = await apiService.obterComparativoObras();
        setComparacao(response.data.obras);
      } catch (err) {
        setError('Erro ao carregar comparativo');
        console.error(err);
      } finally {
        setLoading(false);
      }
    };

    fetchComparacao();
  }, []);

  if (loading) {
    return (
      <div className="flex items-center justify-center h-screen">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-600 mx-auto mb-4"></div>
          <p className="text-gray-600">Carregando comparativo...</p>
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

  return (
    <div>
      <div className="mb-8">
        <h1 className="text-3xl font-bold text-gray-900 mb-2">Comparativo de Obras</h1>
        <p className="text-gray-600">Análise comparativa do desempenho financeiro de todas as obras</p>
      </div>

      {/* Gráfico Comparativo */}
      <div className="bg-white rounded-lg shadow p-6 mb-8">
        <h2 className="text-xl font-bold text-gray-900 mb-6">Receitas vs Despesas</h2>
        {comparacao.length > 0 ? (
          <ResponsiveContainer width="100%" height={400}>
            <BarChart data={comparacao}>
              <CartesianGrid strokeDasharray="3 3" />
              <XAxis
                dataKey="obra_nome"
                angle={-45}
                textAnchor="end"
                height={100}
              />
              <YAxis />
              <Tooltip
                formatter={(value) =>
                  `R$ ${value.toLocaleString('pt-BR', { minimumFractionDigits: 2 })}`
                }
              />
              <Legend />
              <Bar dataKey="total_receitas" fill="#22c55e" name="Receitas" />
              <Bar dataKey="total_despesas" fill="#ef4444" name="Despesas" />
            </BarChart>
          </ResponsiveContainer>
        ) : (
          <p className="text-gray-500 text-center py-8">Nenhum dado disponível</p>
        )}
      </div>

      {/* Tabela Comparativa */}
      <div className="bg-white rounded-lg shadow overflow-x-auto">
        <table className="w-full">
          <thead>
            <tr className="bg-gray-50 border-b border-gray-200">
              <th className="px-6 py-3 text-left text-sm font-semibold text-gray-700">Obra</th>
              <th className="px-6 py-3 text-right text-sm font-semibold text-gray-700">Receitas</th>
              <th className="px-6 py-3 text-right text-sm font-semibold text-gray-700">Despesas</th>
              <th className="px-6 py-3 text-right text-sm font-semibold text-gray-700">Saldo</th>
              <th className="px-6 py-3 text-right text-sm font-semibold text-gray-700">Margem %</th>
            </tr>
          </thead>
          <tbody>
            {comparacao.map((obra) => (
              <tr key={obra.centro_custo_id} className="border-b border-gray-200 hover:bg-gray-50">
                <td className="px-6 py-4 font-medium text-gray-900">{obra.obra_nome}</td>
                <td className="px-6 py-4 text-right">
                  <span className="text-green-600 font-medium">
                    R$ {obra.total_receitas.toLocaleString('pt-BR', { minimumFractionDigits: 2 })}
                  </span>
                </td>
                <td className="px-6 py-4 text-right">
                  <span className="text-red-600 font-medium">
                    R$ {obra.total_despesas.toLocaleString('pt-BR', { minimumFractionDigits: 2 })}
                  </span>
                </td>
                <td className={`px-6 py-4 text-right font-medium ${
                  obra.saldo >= 0 ? 'text-green-600' : 'text-red-600'
                }`}>
                  R$ {obra.saldo.toLocaleString('pt-BR', { minimumFractionDigits: 2 })}
                </td>
                <td className={`px-6 py-4 text-right font-medium ${
                  obra.margem_percentual >= 0 ? 'text-green-600' : 'text-red-600'
                }`}>
                  {obra.margem_percentual.toLocaleString('pt-BR', { minimumFractionDigits: 2 })}%
                </td>
              </tr>
            ))}
          </tbody>
        </table>

        {comparacao.length === 0 && (
          <div className="px-6 py-12 text-center text-gray-500">
            Nenhuma obra para comparar
          </div>
        )}
      </div>

      {/* Resumo Geral */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-4 mt-8">
        <div className="bg-white rounded-lg shadow p-6">
          <p className="text-sm font-medium text-gray-600 mb-2">Total de Receitas</p>
          <p className="text-2xl font-bold text-green-600">
            R$ {comparacao
              .reduce((sum, o) => sum + o.total_receitas, 0)
              .toLocaleString('pt-BR', { minimumFractionDigits: 2 })}
          </p>
        </div>

        <div className="bg-white rounded-lg shadow p-6">
          <p className="text-sm font-medium text-gray-600 mb-2">Total de Despesas</p>
          <p className="text-2xl font-bold text-red-600">
            R$ {comparacao
              .reduce((sum, o) => sum + o.total_despesas, 0)
              .toLocaleString('pt-BR', { minimumFractionDigits: 2 })}
          </p>
        </div>

        <div className="bg-white rounded-lg shadow p-6">
          <p className="text-sm font-medium text-gray-600 mb-2">Saldo Total</p>
          <p className={`text-2xl font-bold ${
            comparacao.reduce((sum, o) => sum + o.saldo, 0) >= 0
              ? 'text-green-600'
              : 'text-red-600'
          }`}>
            R$ {comparacao
              .reduce((sum, o) => sum + o.saldo, 0)
              .toLocaleString('pt-BR', { minimumFractionDigits: 2 })}
          </p>
        </div>
      </div>
    </div>
  );
}

export default Comparativo;
