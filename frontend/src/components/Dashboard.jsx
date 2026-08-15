import React from 'react';
import { Link } from 'react-router-dom';

function Dashboard() {
  return (
    <div className="space-y-4">
      <div className="grid grid-cols-2 gap-3">
        {[
          { label: 'Tracked', value: '12', icon: '📦' },
          { label: 'Changes', value: '4', icon: '🔄' },
          { label: 'Claims', value: '37', icon: '🔍' },
          { label: 'Alerts', value: '2', icon: '🚨' },
        ].map((stat, i) => (
          <div key={i} className="bg-white rounded-xl p-4 shadow-sm border border-gray-100">
            <p className="text-xs text-gray-400">{stat.icon} {stat.label}</p>
            <p className="text-2xl font-bold text-purple-600">{stat.value}</p>
          </div>
        ))}
      </div>

      <div className="bg-gradient-to-r from-purple-50 to-indigo-50 rounded-xl p-5 border border-purple-100">
        <div className="flex justify-between items-center">
          <span className="text-sm font-medium">💡 Integrity</span>
          <span className="text-2xl font-bold text-purple-600">71</span>
        </div>
        <div className="w-full bg-white rounded-full h-2 mt-2">
          <div className="bg-purple-600 h-2 rounded-full" style={{ width: '71%' }}></div>
        </div>
      </div>

      <div className="grid grid-cols-2 gap-3">
        <Link to="/scan" className="bg-purple-600 text-white text-center py-3 rounded-xl font-semibold hover:bg-purple-700 transition">
          📷 Scan
        </Link>
        <Link to="/compare" className="border-2 border-purple-200 text-purple-600 text-center py-3 rounded-xl font-semibold hover:bg-purple-50 transition">
          ⚔️ Compare
        </Link>
      </div>
    </div>
  );
}

export default Dashboard;