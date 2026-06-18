import React, { useState, useEffect } from 'react';
import { apiService } from '../services/api';
import { Upload, CheckCircle, AlertCircle, Clock } from 'lucide-react';

function Importacao() {
  const [files, setFiles] = useState({
    centroCusto: null,
    planoConta: null,
    caixa: null,
  });
  const [results, setResults] = useState({});
  const [loading, setLoading] = useState({});
  const [logs, setLogs] = useState([]);
  const [logsLoading, setLogsLoading] = useState(true);

  useEffect(() => {
    fetchLogs();
  }, []);

  const fetchLogs = async () => {
    try {
      setLogsLoading(true);
      const response = await apiService.obterLogsImportacao();
      setLogs(response.data.logs);
    } catch (err) {
      console.error('Erro ao buscar logs:', err);
    } finally {
      setLogsLoading(false);
    }
  };

  const handleFileChange = (type, file) => {
    setFiles(prev => ({ ...prev, [type]: file }));
  };

  const handleImport = async (type, fileType) => {
    const file = files[type];
    if (!file) {
      alert('Selecione um arquivo');
      return;
    }

    setLoading(prev => ({ ...prev, [type]: true }));

    try {
      let response;
      if (fileType === 'centro-custo') {
        response = await apiService.importarCentroCusto(file);
      } else if (fileType === 'plano-conta') {
        response = await apiService.importarPlanoConta(file);
      } else if (fileType === 'caixa') {
        response = await apiService.importarCaixa(file);
      }

      setResults(prev => ({
        ...prev,
        [type]: { success: response.data.sucesso !== false, data: response.data },
      }));

      setFiles(prev => ({ ...prev, [type]: null }));
      setTimeout(fetchLogs, 1000);
    } catch (err) {
      setResults(prev => ({
        ...prev,
        [type]: { success: false, error: err.response?.data?.erro || err.message },
      }));
    } finally {
      setLoading(prev => ({ ...prev, [type]: false }));
    }
  };

  const ImportSection = ({ title, type, fileType, description }) => {
    const result = results[type];

    return (
      <div className="bg-white rounded-lg shadow p-6 mb-6">
        <h3 className="text-lg font-bold text-gray-900 mb-2">{title}</h3>
        <p className="text-gray-600 text-sm mb-4">{description}</p>

        <div className="flex gap-4 items-end">
          <div className="flex-1">
            <label className="block text-sm font-medium text-gray-700 mb-2">
              Selecione arquivo (CSV ou Excel)
            </label>
            <input
              type="file"
              accept=".csv,.xlsx,.xls"
              onChange={(e) => handleFileChange(type, e.target.files?.[0])}
              className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
              disabled={loading[type]}
            />
          </div>
          <button
            onClick={() => handleImport(type, fileType)}
            disabled={!files[type] || loading[type]}
            className="bg-blue-600 text-white px-6 py-2 rounded-lg hover:bg-blue-700 disabled:bg-gray-400 transition flex items-center gap-2"
          >
            <Upload size={20} />
            {loading[type] ? 'Importando...' : 'Importar'}
          </button>
        </div>

        {result && (
          <div className={`mt-4 p-4 rounded-lg ${result.success ? 'bg-green-50 border border-green-200' : 'bg-red-50 border border-red-200'}`}>
            <div className="flex items-center gap-2 mb-2">
              {result.success ? (
                <CheckCircle size={20} className="text-green-600" />
              ) : (
                <AlertCircle size={20} className="text-red-600" />
              )}
              <span className={`font-medium ${result.success ? 'text-green-700' : 'text-red-700'}`}>
                {result.success ? 'Importação bem-sucedida!' : 'Erro na importação'}
              </span>
            </div>
            {result.data && (
              <div className={`text-sm ${result.success ? 'text-green-700' : 'text-red-700'}`}>
                <p>Total: {result.data.total}</p>
                <p>Importados: {result.data.importados}</p>
                {result.data.erros > 0 && <p>Erros: {result.data.erros}</p>}
              </div>
            )}
            {result.error && (
              <p className="text-sm text-red-700">{result.error}</p>
            )}
          </div>
        )}
      </div>
    );
  };

  return (
    <div>
      <div className="mb-8">
        <h1 className="text-3xl font-bold text-gray-900 mb-2">Importar Dados</h1>
        <p className="text-gray-600">Carregue os arquivos para atualizar os dados do BI</p>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6 mb-8">
        <ImportSection
          title="Centros de Custo"
          type="centroCusto"
          fileType="centro-custo"
          description="Arquivo com as obras (centros de custo)"
        />

        <ImportSection
          title="Plano de Contas"
          type="planoConta"
          fileType="plano-conta"
          description="Arquivo com a classificação de contas"
        />
      </div>

      <ImportSection
        title="Transações de Caixa/Banco"
        type="caixa"
        fileType="caixa"
        description="Arquivo com as despesas e receitas"
      />

      {/* Histórico de Importações */}
      <div className="bg-white rounded-lg shadow mt-8">
        <div className="px-6 py-4 border-b border-gray-200">
          <h2 className="text-xl font-bold text-gray-900">Histórico de Importações</h2>
        </div>

        {logsLoading ? (
          <div className="px-6 py-8 text-center">
            <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-blue-600 mx-auto"></div>
          </div>
        ) : logs.length === 0 ? (
          <div className="px-6 py-8 text-center text-gray-500">
            Nenhuma importação realizada
          </div>
        ) : (
          <div className="overflow-x-auto">
            <table className="w-full">
              <thead>
                <tr className="bg-gray-50 border-b border-gray-200">
                  <th className="px-6 py-3 text-left text-sm font-semibold text-gray-700">Arquivo</th>
                  <th className="px-6 py-3 text-left text-sm font-semibold text-gray-700">Tipo</th>
                  <th className="px-6 py-3 text-right text-sm font-semibold text-gray-700">Total</th>
                  <th className="px-6 py-3 text-right text-sm font-semibold text-gray-700">Importados</th>
                  <th className="px-6 py-3 text-right text-sm font-semibold text-gray-700">Erros</th>
                  <th className="px-6 py-3 text-left text-sm font-semibold text-gray-700">Status</th>
                  <th className="px-6 py-3 text-left text-sm font-semibold text-gray-700">Data</th>
                </tr>
              </thead>
              <tbody>
                {logs.map((log) => (
                  <tr key={log.id} className="border-b border-gray-200 hover:bg-gray-50">
                    <td className="px-6 py-4 text-sm">{log.arquivo_nome}</td>
                    <td className="px-6 py-4 text-sm">{log.tipo_arquivo}</td>
                    <td className="px-6 py-4 text-right text-sm">{log.total_registros}</td>
                    <td className="px-6 py-4 text-right text-sm text-green-600">{log.registros_importados}</td>
                    <td className="px-6 py-4 text-right text-sm text-red-600">{log.registros_erro}</td>
                    <td className="px-6 py-4 text-sm">
                      <div className="flex items-center gap-2">
                        {log.status === 'SUCESSO' ? (
                          <>
                            <CheckCircle size={16} className="text-green-600" />
                            <span className="text-green-700">Sucesso</span>
                          </>
                        ) : log.status === 'ERRO' ? (
                          <>
                            <AlertCircle size={16} className="text-red-600" />
                            <span className="text-red-700">Erro</span>
                          </>
                        ) : (
                          <>
                            <Clock size={16} className="text-amber-600" />
                            <span className="text-amber-700">Parcial</span>
                          </>
                        )}
                      </div>
                    </td>
                    <td className="px-6 py-4 text-sm text-gray-600">
                      {new Date(log.data_importacao).toLocaleString('pt-BR')}
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </div>
    </div>
  );
}

export default Importacao;
