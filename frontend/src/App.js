import React, { useState, useEffect } from 'react';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import Navbar from './components/Navbar';
import Dashboard from './pages/Dashboard';
import Importacao from './pages/Importacao';
import Obra from './pages/Obra';
import DRE from './pages/DRE';
import Comparativo from './pages/Comparativo';
import './App.css';

function App() {
  return (
    <Router>
      <div className="App">
        <Navbar />
        <main className="min-h-screen bg-gray-50">
          <Routes>
            <Route path="/" element={<Dashboard />} />
            <Route path="/importacao" element={<Importacao />} />
            <Route path="/obra/:id" element={<Obra />} />
            <Route path="/obra/:id/dre" element={<DRE />} />
            <Route path="/comparativo" element={<Comparativo />} />
          </Routes>
        </main>
      </div>
    </Router>
  );
}

export default App;
