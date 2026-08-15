import React, { useState } from 'react';
import { motion } from 'framer-motion';

function EvidenceExplorer({ investigation }) {
  const [expanded, setExpanded] = useState(false);

  if (!investigation) return null;

  const evidence = {
    'Claim Analysis': investigation.claim_analysis,
    'Change Analysis': investigation.change_analysis,
    'Integrity Score': investigation.integrity_score,
    'Risk Signals': investigation.risk_signals,
    'Metadata': {
      'Product ID': investigation.product_id,
      'Total Versions': investigation.total_versions,
      'Scan Date': investigation.scan_date,
      'Timestamp': investigation.timestamp
    }
  };

  return (
    <div className="card">
      <button
        onClick={() => setExpanded(!expanded)}
        className="flex items-center justify-between w-full"
      >
        <h3 className="font-semibold">🔍 Evidence Explorer</h3>
        <span className="text-purple-600">
          {expanded ? '🔼 Hide' : '🔽 Show Evidence'}
        </span>
      </button>

      {expanded && (
        <motion.div
          initial={{ opacity: 0, height: 0 }}
          animate={{ opacity: 1, height: 'auto' }}
          className="mt-4 space-y-4"
        >
          {Object.entries(evidence).map(([key, value]) => (
            <div key={key} className="bg-gray-50 rounded-lg p-4">
              <h4 className="font-medium text-sm text-gray-700 mb-2">{key}</h4>
              <pre className="text-xs bg-white p-3 rounded border border-gray-200 overflow-x-auto whitespace-pre-wrap">
                {JSON.stringify(value, null, 2)}
              </pre>
            </div>
          ))}
          
          <div className="bg-blue-50 border border-blue-200 p-3 rounded-lg">
            <p className="text-sm text-blue-700">
              💡 This evidence is used by the AI to generate the investigation report.
              All conclusions are based on structured data extracted from the label.
            </p>
          </div>
        </motion.div>
      )}
    </div>
  );
}

export default EvidenceExplorer;