import React from 'react';
import { Link } from 'react-router-dom';
import { BarChart3, Upload, Building2, DollarSign } from 'lucide-react';

function Navbar() {
  return (
    <nav className="bg-blue-600 text-white shadow-lg">
      <div className="max-w-7xl mx-auto px-4 py-4">
        <div className="flex items-center justify-between">
          <Link to="/" className="flex items-center gap-2 text-2xl font-bold">
            <BarChart3 size={32} />
            <span>BI Obras</span>
          </Link>

          <div className="flex items-center gap-8">
            <Link
              to="/"
              className="flex items-center gap-2 hover:bg-blue-700 px-3 py-2 rounded transition"
            >
              <BarChart3 size={20} />
              <span>Dashboard</span>
            </Link>

            <Link
              to="/comparativo"
              className="flex items-center gap-2 hover:bg-blue-700 px-3 py-2 rounded transition"
            >
              <DollarSign size={20} />
              <span>Comparativo</span>
            </Link>

            <Link
              to="/importacao"
              className="flex items-center gap-2 hover:bg-blue-700 px-3 py-2 rounded transition"
            >
              <Upload size={20} />
              <span>Importar</span>
            </Link>
          </div>
        </div>
      </div>
    </nav>
  );
}

export default Navbar;
