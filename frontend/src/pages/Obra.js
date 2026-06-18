import React, { useState, useEffect } from 'react';
import { useParams, Link } from 'react-router-dom';
import { apiService } from '../services/api';
import Card from '../components/Card';
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer, BarChart, Bar } from 'recharts';
import { TrendingUp, TrendingDown, DollarSign } from 'lucide-react';

function Obra() {
  const { id } = useParams();
  const [resumo, setResumo] = useState(null);
  const [evolucao, setEvolucao] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [agrupamento, setAgrupamento] = useState('mes');

  useEffect(() => {
    const fetchData = async () => {
      try {
        setLoading(true);
        const [resumoResponse, evolucaoResponse] = await Promise.all([
          apiService.obterResumoObra(id),
          apiService.obterEvolucaoObra(id, agrupamento),
        ]);
        setResumo(resumoResponse.data);
        setEvolucao(evolucaoResponse.data.evolucao);
      } catch (err) {
        setError('Erro ao carregar dados da obra');
        console.error(err);
      } finally {
        setLoading(false);
      }
    };

    fetchData();
  }, [id, agrupamento]);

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

  return (
    <div>
      <div className="mb-8">
        <Link to="/" className="text-blue-600 hover:text-blue-900 mb-4 block">
          ← Voltar
        </Link>
        <h1 className="text-3xl font-bold text-gray-900 mb-2">{resumo?.obra_nome}</h1>
        <p className="text-gray-600">ID: {resumo?.centro_custo_id}</p>
      </div>

      {/* Cards de Resumo */}
      <div className="grid grid-cols-1 md:grid-cols-4 gap-4 mb-8">
        <Card
          title="Receitas"
          value={`R$ ${parseFloat(resumo?.total_receitas || 0).toLocaleString('pt-BR', { minimumFractionDigits: 2 })}`}
          icon={TrendingUp}
          color="green"
        />
        <Card
          title="Despesas"
          value={`R$ ${parseFloat(resumo?.total_despesas || 0).toLocaleString('pt-BR', { minimumFractionDigits: 2 })}`}
          icon={TrendingDown}
          color="red"
        />
        <Card
          title="Saldo"
          value={`R$ ${parseFloat(resumo?.saldo || 0).toLocaleString('pt-BR', { minimumFractionDigits: 2 })}`}
          icon={DollarSign}
          color={parseFloat(resumo?.saldo || 0) >= 0 ? 'green' : 'red'}
        />
        <Card
          title="Transações"
          value={resumo?.transacoes_count || 0}
        />
      </div>

      {/* Botão DRE */}
      <div className="mb-8">
        <Link
          to={`/obra/${id}/dre`}
          className="bg-blue-600 text-white px-6 py-3 rounded-lg hover:bg-blue-700 transition inline-block font-medium"
        >
          Ver DRE
        </Link>
      </div>

      {/* Gráfico de Evolução */}
      <div className="bg-white rounded-lg shadow p-6 mb-8">
        <div className="flex items-center justify-between mb-6">
          <h2 className="text-xl font-bold text-gray-900">Evolução Financeira</h2>
          <div className="flex gap-2">
            <button
              onClick={() => setAgrupamento('mes')}
              className={`px-4 py-2 rounded transition ${
                agrupamento === 'mes'
                  ? 'bg-blue-600 text-white'
                  : 'bg-gray-200 text-gray-700 hover:bg-gray-300'
              }`}
            >
              Mês
            </button>
            <button
              onClick={() => setAgrupamento('trimestre')}
              className={`px-4 py-2 rounded transition ${
                agrupamento === 'trimestre'
                  ? 'bg-blue-600 text-white'
                  : 'bg-gray-200 text-gray-700 hover:bg-gray-300'
              }`}
            >
              Trimestre
            </button>
            <button
              onClick={() => setAgrupamento('ano')}
              className={`px-4 py-2 rounded transition ${
                agrupamento === 'ano'
                  ? 'bg-blue-600 text-white'
                  : 'bg-gray-200 text-gray-700 hover:bg-gray-300'
              }`}
            >
              Ano
            </button>
          </div>
        </div>

        {evolucao.length > 0 ? (
          <ResponsiveContainer width="100%" height={400}>
            <BarChart data={evolucao}>
              <CartesianGrid strokeDasharray="3 3" />
              <XAxis dataKey="periodo" />
              <YAxis />
              <Tooltip
                formatter={(value) =>
                  `R$ ${value.toLocaleString('pt-BR', { minimumFractionDigits: 2 })}`
                }
              />
              <Legend />
              <Bar dataKey="receitas" fill="#22c55e" name="Receitas" />
              <Bar dataKey="despesas" fill="#ef4444" name="Despesas" />
              <Bar dataKey="saldo" fill="#3b82f6" name="Saldo" />
            </BarChart>
          </ResponsiveContainer>
        ) : (
          <p className="text-gray-500 text-center py-8">Nenhum dado disponível</p>
        )}
      </div>
    </div>
  );
}

export default Obra;
