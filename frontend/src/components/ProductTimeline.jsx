import React from 'react';
import { motion } from 'framer-motion';

function ProductTimeline({ versions }) {
  if (!versions || versions.length === 0) {
    return (
      <div className="card">
        <h3 className="font-semibold mb-3">📈 Product Timeline</h3>
        <p className="text-sm text-gray-500">No version history available</p>
      </div>
    );
  }

  return (
    <div className="card">
      <h3 className="font-semibold mb-4">📈 Product Timeline</h3>
      <div className="space-y-4">
        {versions.map((version, index) => (
          <motion.div
            key={index}
            initial={{ opacity: 0, x: -20 }}
            animate={{ opacity: 1, x: 0 }}
            transition={{ delay: index * 0.1 }}
            className="relative pl-6 border-l-2 border-purple-300 last:border-l-0"
          >
            <div className="absolute left-[-6px] top-1 w-3 h-3 bg-purple-600 rounded-full"></div>
            <div className="bg-gray-50 p-3 rounded-lg">
              <div className="flex items-center justify-between">
                <span className="font-medium text-sm">
                  Version {version.version || index + 1}
                </span>
                <span className="text-xs text-gray-500">
                  {version.date ? new Date(version.date).toLocaleDateString() : 'Recent'}
                </span>
              </div>
              <div className="mt-2 flex gap-4 text-xs text-gray-600">
                <span>📦 {version.ingredients_count || 0} ingredients</span>
                <span>📋 {version.claims?.length || 0} claims</span>
              </div>
              {version.nutrition && (
                <div className="mt-2 flex flex-wrap gap-2">
                  {Object.entries(version.nutrition).slice(0, 3).map(([key, value]) => (
                    <span key={key} className="bg-white px-2 py-1 rounded text-xs">
                      {key}: {value}
                    </span>
                  ))}
                </div>
              )}
            </div>
          </motion.div>
        ))}
      </div>
    </div>
  );
}

export default ProductTimeline;