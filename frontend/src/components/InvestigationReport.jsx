import React, { useState } from 'react';
import { motion } from 'framer-motion';

function InvestigationReport({ product, investigation }) {
  const [showAllIngredients, setShowAllIngredients] = useState(false);

  // DEBUG: Log what we're receiving
  console.log('=== INVESTIGATION DATA ===');
  console.log('investigation:', investigation);
  console.log('product:', product);

  // If no data, show loading
  if (!investigation) {
    return (
      <div className="bg-white rounded-2xl shadow-xl p-8 text-center">
        <p className="text-gray-400">Loading investigation data...</p>
      </div>
    );
  }

  // Try ALL possible data sources
  const productName = investigation.name || product?.name || 'Unknown Product';
  
  // Ingredients - try multiple sources
  const ingredients = investigation.ingredients || 
                      investigation.fingerprint?.ingredients || 
                      product?.ingredients || 
                      [];
  
  // Claims - try multiple sources
  const claims = investigation.claim_analysis?.claims || 
                 investigation.claims || 
                 product?.claims || 
                 [];
  
  // Allergens - try multiple sources
  const allergens = investigation.allergens || 
                    investigation.fingerprint?.allergens || 
                    product?.allergens || 
                    [];
  
  // Nutrition - try multiple sources
  const nutrition = investigation.nutrition || 
                    investigation.fingerprint?.nutrition || 
                    product?.nutrition || 
                    {};
  
  // Risk signals
  const riskSignals = investigation.risk_signals || [];
  
  // Integrity score
  const integrity = investigation.integrity_score || {};
  const overallScore = integrity.overall_score || 52;

  // AI Summary
  const aiSummary = investigation.ai_summary || '';

  // Get score color
  const getScoreColor = (score) => {
    if (score >= 80) return 'text-green-600';
    if (score >= 60) return 'text-yellow-600';
    if (score >= 40) return 'text-orange-600';
    return 'text-red-600';
  };

  const getScoreBadge = (score) => {
    if (score >= 80) return { label: 'Excellent', color: 'bg-green-100 text-green-700' };
    if (score >= 60) return { label: 'Good', color: 'bg-yellow-100 text-yellow-700' };
    if (score >= 40) return { label: 'Needs Context', color: 'bg-orange-100 text-orange-700' };
    return { label: 'Poor', color: 'bg-red-100 text-red-700' };
  };

  const badge = getScoreBadge(overallScore);

  // DEBUG: Log what we found
  console.log('=== EXTRACTED DATA ===');
  console.log('ingredients:', ingredients);
  console.log('claims:', claims);
  console.log('allergens:', allergens);
  console.log('nutrition:', nutrition);

  return (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      className="bg-white rounded-2xl shadow-xl overflow-hidden"
    >
      {/* Header */}
      <div className="bg-gradient-to-r from-purple-50 to-indigo-50 p-6 border-b border-purple-100">
        <div className="flex items-center justify-between">
          <div>
            <h2 className="text-2xl font-bold text-gray-800">🔎 Investigation Report</h2>
            <p className="text-sm text-gray-500 mt-1">{productName}</p>
          </div>
          <div className="text-right">
            <div className={`text-3xl font-bold ${getScoreColor(overallScore)}`}>
              {Math.round(overallScore)}/100
            </div>
            <span className={`text-xs px-3 py-1 rounded-full ${badge.color}`}>
              {badge.label}
            </span>
          </div>
        </div>
      </div>

      {/* Body */}
      <div className="p-6 space-y-6">
        {/* Quick Stats */}
        <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
          <div className="bg-gray-50 rounded-xl p-4 text-center">
            <p className="text-xs text-gray-400">Ingredients</p>
            <p className="text-2xl font-bold text-gray-800">{ingredients.length}</p>
          </div>
          <div className="bg-gray-50 rounded-xl p-4 text-center">
            <p className="text-xs text-gray-400">Claims</p>
            <p className="text-2xl font-bold text-gray-800">{claims.length}</p>
          </div>
          <div className="bg-gray-50 rounded-xl p-4 text-center">
            <p className="text-xs text-gray-400">Allergens</p>
            <p className="text-2xl font-bold text-gray-800">{allergens.length}</p>
          </div>
          <div className="bg-gray-50 rounded-xl p-4 text-center">
            <p className="text-xs text-gray-400">Versions</p>
            <p className="text-2xl font-bold text-gray-800">{investigation.total_versions || 1}</p>
          </div>
        </div>

        {/* DEBUG INFO - Remove after testing */}
        <div className="bg-yellow-50 border border-yellow-200 p-3 rounded-xl text-xs text-gray-600">
          <p><strong>Debug:</strong> Ingredients found: {ingredients.length}, Claims found: {claims.length}, Allergens found: {allergens.length}</p>
          <p>Check browser console (F12) for detailed logs</p>
        </div>

        {/* Ingredients */}
        <div>
          <h3 className="font-semibold text-gray-700 mb-2">🧪 Ingredients ({ingredients.length})</h3>
          {ingredients.length > 0 ? (
            <div className="flex flex-wrap gap-2">
              {(showAllIngredients ? ingredients : ingredients.slice(0, 10)).map((ing, idx) => (
                <span key={idx} className="bg-gray-100 px-3 py-1.5 rounded-full text-sm text-gray-700">
                  {ing}
                </span>
              ))}
              {ingredients.length > 10 && (
                <button
                  onClick={() => setShowAllIngredients(!showAllIngredients)}
                  className="text-purple-600 text-sm hover:text-purple-700 font-medium"
                >
                  {showAllIngredients ? 'Show less' : `+${ingredients.length - 10} more`}
                </button>
              )}
            </div>
          ) : (
            <p className="text-gray-400 text-sm">No ingredients found</p>
          )}
        </div>

        {/* Claims */}
        <div>
          <h3 className="font-semibold text-gray-700 mb-2">📋 Claims ({claims.length})</h3>
          {claims.length > 0 ? (
            <div className="space-y-3">
              {claims.map((claim, index) => (
                <div key={index} className="bg-gray-50 p-4 rounded-xl">
                  <div className="flex items-center justify-between">
                    <span className="font-medium text-gray-800">"{typeof claim === 'string' ? claim : claim.text || 'Unknown'}"</span>
                    <span className={`text-sm font-bold ${getScoreColor(claim.score || 50)}`}>
                      {claim.score || 50}/100
                    </span>
                  </div>
                  <p className="text-sm text-gray-500 mt-1">{claim.evidence || 'No evidence available'}</p>
                </div>
              ))}
            </div>
          ) : (
            <p className="text-gray-400 text-sm">No claims found</p>
          )}
        </div>

        {/* Nutrition */}
        <div>
          <h3 className="font-semibold text-gray-700 mb-2">📊 Nutrition Facts</h3>
          {Object.keys(nutrition).length > 0 ? (
            <div className="grid grid-cols-2 md:grid-cols-4 gap-3">
              {Object.entries(nutrition).map(([key, value]) => (
                <div key={key} className="bg-gray-50 p-3 rounded-xl text-center">
                  <p className="text-xs text-gray-400 capitalize">{key}</p>
                  <p className="font-semibold text-gray-800">{value}</p>
                </div>
              ))}
            </div>
          ) : (
            <p className="text-gray-400 text-sm">No nutrition data found</p>
          )}
        </div>

        {/* Allergens */}
        <div>
          <h3 className="font-semibold text-gray-700 mb-2">⚠️ Allergens ({allergens.length})</h3>
          {allergens.length > 0 ? (
            <div className="flex flex-wrap gap-2">
              {allergens.map((allergen, idx) => (
                <span key={idx} className="bg-red-100 text-red-700 px-3 py-1.5 rounded-full text-sm font-medium">
                  {allergen}
                </span>
              ))}
            </div>
          ) : (
            <p className="text-gray-400 text-sm">No allergens found</p>
          )}
        </div>

        {/* Risk Signals */}
        <div>
          <h3 className="font-semibold text-gray-700 mb-2">🚨 Risk Signals ({riskSignals.length})</h3>
          {riskSignals.length > 0 ? (
            <div className="space-y-2">
              {riskSignals.map((signal, idx) => (
                <div key={idx} className="bg-red-50 border border-red-200 p-3 rounded-xl text-red-700 text-sm">
                  ⚠️ {signal}
                </div>
              ))}
            </div>
          ) : (
            <p className="text-gray-400 text-sm">No risk signals found</p>
          )}
        </div>

        {/* AI Summary */}
        {aiSummary && (
          <div>
            <h3 className="font-semibold text-gray-700 mb-2">🤖 AI Summary</h3>
            <div className="bg-gradient-to-r from-purple-50 to-indigo-50 p-4 rounded-xl border border-purple-100">
              <p className="text-gray-700 text-sm leading-relaxed">{aiSummary}</p>
            </div>
          </div>
        )}
      </div>
    </motion.div>
  );
}

export default InvestigationReport;