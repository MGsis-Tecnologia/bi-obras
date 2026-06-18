import React, { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import { apiService } from '../services/api';
import Card from '../components/Card';
import { TrendingUp, TrendingDown, DollarSign, Building2 } from 'lucide-react';

function Dashboard() {
  const [obras, setObras] = useState([]);
  const [resumos, setResumos] = useState({});
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    const fetchData = async () => {
      try {
        setLoading(true);
        const response = await apiService.obterObras();
        const obrasData = response.data.obras;
        setObras(obrasData);

        // Buscar resumo de cada obra
        const resumosData = {};
        for (const obra of obrasData) {
          try {
            const resumoResponse = await apiService.obterResumoObra(obra.centro_custo_id);
            resumosData[obra.centro_custo_id] = resumoResponse.data;
          } catch (err) {
            console.error(`Erro ao buscar resumo da obra ${obra.centro_custo_id}:`, err);
          }
        }
        setResumos(resumosData);
      } catch (err) {
        setError('Erro ao carregar dados das obras');
        console.error(err);
      } finally {
        setLoading(false);
      }
    };

    fetchData();
  }, []);

  if (loading) {
    return (
      <div className="flex items-center justify-center h-screen">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-600 mx-auto mb-4"></div>
          <p className="text-gray-600">Carregando dados...</p>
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

  const totalReceitas = Object.values(resumos).reduce(
    (sum, r) => sum + parseFloat(r.total_receitas || 0),
    0
  );
  const totalDespesas = Object.values(resumos).reduce(
    (sum, r) => sum + parseFloat(r.total_despesas || 0),
    0
  );
  const saldoTotal = totalReceitas - totalDespesas;

  return (
    <div>
      <div className="mb-8">
        <h1 className="text-3xl font-bold text-gray-900 mb-2">Dashboard</h1>
        <p className="text-gray-600">Visão geral de todas as obras</p>
      </div>

      {/* Cards de Resumo Geral */}
      <div className="grid grid-cols-1 md:grid-cols-4 gap-4 mb-8">
        <Card
          title="Obras"
          value={obras.length}
          icon={Building2}
          color="blue"
        />
        <Card
          title="Receitas Totais"
          value={`R$ ${totalReceitas.toLocaleString('pt-BR', { minimumFractionDigits: 2 })}`}
          icon={TrendingUp}
          color="green"
        />
        <Card
          title="Despesas Totais"
          value={`R$ ${totalDespesas.toLocaleString('pt-BR', { minimumFractionDigits: 2 })}`}
          icon={TrendingDown}
          color="red"
        />
        <Card
          title="Saldo"
          value={`R$ ${saldoTotal.toLocaleString('pt-BR', { minimumFractionDigits: 2 })}`}
          icon={DollarSign}
          color={saldoTotal >= 0 ? 'green' : 'red'}
        />
      </div>

      {/* Lista de Obras */}
      <div className="bg-white rounded-lg shadow">
        <div className="px-6 py-4 border-b border-gray-200">
          <h2 className="text-xl font-bold text-gray-900">Obras</h2>
        </div>

        <div className="overflow-x-auto">
          <table className="w-full">
            <thead>
              <tr className="bg-gray-50 border-b border-gray-200">
                <th className="px-6 py-3 text-left text-sm font-semibold text-gray-700">Obra</th>
                <th className="px-6 py-3 text-right text-sm font-semibold text-gray-700">Receitas</th>
                <th className="px-6 py-3 text-right text-sm font-semibold text-gray-700">Despesas</th>
                <th className="px-6 py-3 text-right text-sm font-semibold text-gray-700">Saldo</th>
                <th className="px-6 py-3 text-center text-sm font-semibold text-gray-700">Ações</th>
              </tr>
            </thead>
            <tbody>
              {obras.map((obra) => {
                const resumo = resumos[obra.centro_custo_id] || {};
                const receitas = parseFloat(resumo.total_receitas || 0);
                const despesas = parseFloat(resumo.total_despesas || 0);
                const saldo = receitas - despesas;

                return (
                  <tr key={obra.centro_custo_id} className="border-b border-gray-200 hover:bg-gray-50">
                    <td className="px-6 py-4">
                      <div>
                        <p className="font-medium text-gray-900">{obra.obra_nome}</p>
                        <p className="text-sm text-gray-500">{obra.codigo}</p>
                      </div>
                    </td>
                    <td className="px-6 py-4 text-right text-green-600 font-medium">
                      R$ {receitas.toLocaleString('pt-BR', { minimumFractionDigits: 2 })}
                    </td>
                    <td className="px-6 py-4 text-right text-red-600 font-medium">
                      R$ {despesas.toLocaleString('pt-BR', { minimumFractionDigits: 2 })}
                    </td>
                    <td className={`px-6 py-4 text-right font-medium ${saldo >= 0 ? 'text-green-600' : 'text-red-600'}`}>
                      R$ {saldo.toLocaleString('pt-BR', { minimumFractionDigits: 2 })}
                    </td>
                    <td className="px-6 py-4 text-center">
                      <Link
                        to={`/obra/${obra.centro_custo_id}`}
                        className="text-blue-600 hover:text-blue-900 font-medium text-sm"
                      >
                        Detalhes
                      </Link>
                    </td>
                  </tr>
                );
              })}
            </tbody>
          </table>
        </div>

        {obras.length === 0 && (
          <div className="px-6 py-12 text-center text-gray-500">
            <p>Nenhuma obra encontrada. Comece importando dados!</p>
          </div>
        )}
      </div>
    </div>
  );
}

export default Dashboard;
