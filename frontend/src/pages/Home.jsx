import React from 'react';
import { useNavigate } from 'react-router-dom';
import Scanner from '../components/Scanner';
import Dashboard from '../components/Dashboard';
import ProductTable from '../components/ProductTable';

function Home() {
  const navigate = useNavigate();

  return (
    <div className="pt-20">
      <div className="text-center py-8">
        <h1 className="text-4xl font-bold text-gray-900">
          Food<span className="text-purple-600">Forensic</span>X
        </h1>
        <p className="text-gray-500 mt-1">Scan. Cross-Examine. Detect. Explain.</p>
        <div className="flex flex-wrap justify-center gap-2 mt-4">
          <span className="px-3 py-1 bg-purple-50 text-purple-600 rounded-full text-xs font-medium">🧠 AI-Powered</span>
          <span className="px-3 py-1 bg-green-50 text-green-600 rounded-full text-xs font-medium">📊 Integrity Score</span>
          <span className="px-3 py-1 bg-amber-50 text-amber-600 rounded-full text-xs font-medium">⚡ Real-time</span>
        </div>
      </div>

      <div className="max-w-7xl mx-auto px-4">
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
          <div className="lg:col-span-2 space-y-6">
            <Scanner onScanComplete={(result) => navigate(`/results/${result.product_id}`)} />
            <ProductTable />
          </div>
          <div>
            <Dashboard />
          </div>
        </div>
      </div>
    </div>
  );
}

export default Home;