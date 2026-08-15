import React from 'react';
import { Link } from 'react-router-dom';
import { motion } from 'framer-motion';

function QuickActions() {
  const actions = [
    { 
      icon: '📷', 
      label: 'Scan Product', 
      path: '/scan',
      color: 'bg-purple-100 text-purple-700 hover:bg-purple-200'
    },
    { 
      icon: '⚔️', 
      label: 'Compare Products', 
      path: '/compare',
      color: 'bg-indigo-100 text-indigo-700 hover:bg-indigo-200'
    },
    { 
      icon: '📊', 
      label: 'View Dashboard', 
      path: '/',
      color: 'bg-green-100 text-green-700 hover:bg-green-200'
    },
  ];

  return (
    <div className="card">
      <h3 className="font-semibold mb-3">⚡ Quick Actions</h3>
      <div className="grid grid-cols-3 gap-2">
        {actions.map((action, index) => (
          <motion.div
            key={index}
            whileHover={{ scale: 1.05 }}
            whileTap={{ scale: 0.95 }}
          >
            <Link
              to={action.path}
              className={`${action.color} block text-center p-3 rounded-lg transition-all duration-200`}
            >
              <div className="text-2xl">{action.icon}</div>
              <div className="text-xs font-medium mt-1">{action.label}</div>
            </Link>
          </motion.div>
        ))}
      </div>
    </div>
  );
}

export default QuickActions;