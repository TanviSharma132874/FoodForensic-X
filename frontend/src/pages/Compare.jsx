import React, { useState } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import { motion } from 'framer-motion';
import { compareProducts, searchProducts } from '../utils/api';
import LoadingSpinner from '../components/LoadingSpinner';

function Compare() {
  const { id1, id2 } = useParams();
  const navigate = useNavigate();
  const [product1Input, setProduct1Input] = useState(id1 || '');
  const [product2Input, setProduct2Input] = useState(id2 || '');
  const [comparison, setComparison] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const [searching, setSearching] = useState(false);
  const [suggestions1, setSuggestions1] = useState([]);
  const [suggestions2, setSuggestions2] = useState([]);
  const [showSuggestions1, setShowSuggestions1] = useState(false);
  const [showSuggestions2, setShowSuggestions2] = useState(false);

  const findProductId = async (query) => {
    if (!query || query.trim() === '') return null;
    
    try {
      setSearching(true);
      const result = await searchProducts(query);
      if (result && result.products && result.products.length > 0) {
        // Return the first matching product ID
        return result.products[0].id;
      }
      return null;
    } catch (error) {
      console.error('Search error:', error);
      return null;
    } finally {
      setSearching(false);
    }
  };

  const searchSuggestions = async (query) => {
    if (!query || query.trim().length < 2) {
      setSuggestions1([]);
      setSuggestions2([]);
      return;
    }

    try {
      const result = await searchProducts(query);
      if (result && result.products) {
        // Return suggestions for the specific input
        return result.products;
      }
      return [];
    } catch (error) {
      console.error('Search error:', error);
      return [];
    }
  };

  const handleInputChange = async (value, type) => {
    if (type === 'product1') {
      setProduct1Input(value);
      const results = await searchSuggestions(value);
      setSuggestions1(results);
      setShowSuggestions1(results.length > 0);
    } else {
      setProduct2Input(value);
      const results = await searchSuggestions(value);
      setSuggestions2(results);
      setShowSuggestions2(results.length > 0);
    }
  };

  const selectSuggestion = (product, type) => {
    if (type === 'product1') {
      setProduct1Input(product.name);
      setSuggestions1([]);
      setShowSuggestions1(false);
    } else {
      setProduct2Input(product.name);
      setSuggestions2([]);
      setShowSuggestions2(false);
    }
  };

  const handleCompare = async () => {
    if (!product1Input || !product2Input) {
      setError('Please enter both product names or IDs');
      return;
    }

    if (product1Input === product2Input) {
      setError('Please enter two different products');
      return;
    }

    setLoading(true);
    setError(null);
    setComparison(null);

    try {
      let p1Id = product1Input;
      let p2Id = product2Input;

      // Check if inputs are IDs (UUID format) or names
      const isUUID = (str) => {
        const uuidRegex = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i;
        return uuidRegex.test(str);
      };

      // If not UUID, search for product by name
      if (!isUUID(product1Input)) {
        const found = await findProductId(product1Input);
        if (found) {
          p1Id = found;
        } else {
          setError(`Product "${product1Input}" not found. Please check the name.`);
          setLoading(false);
          return;
        }
      }

      if (!isUUID(product2Input)) {
        const found = await findProductId(product2Input);
        if (found) {
          p2Id = found;
        } else {
          setError(`Product "${product2Input}" not found. Please check the name.`);
          setLoading(false);
          return;
        }
      }

      const result = await compareProducts(p1Id, p2Id);
      setComparison(result);
      
    } catch (err) {
      console.error('Comparison failed:', err);
      setError('Failed to compare products. Please check the names and try again.');
    } finally {
      setLoading(false);
    }
  };

  const getWinnerBadge = (winner) => {
    if (winner === 'product_a') return '🏆 Product A wins!';
    if (winner === 'product_b') return '🏆 Product B wins!';
    return '🤝 Tie!';
  };

  const getWinnerColor = (winner) => {
    if (winner === 'product_a') return 'text-green-600';
    if (winner === 'product_b') return 'text-blue-600';
    return 'text-yellow-600';
  };

  return (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      className="pt-20 max-w-6xl mx-auto px-4"
    >
      <div className="text-center mb-8">
        <div className="text-4xl mb-3">⚔️</div>
        <h1 className="text-3xl font-bold text-gray-800">Compare Products</h1>
        <p className="text-gray-500 mt-1">Battle two products side by side</p>
      </div>

      {/* Input Section */}
      <div className="bg-white rounded-2xl shadow-xl p-8 mb-8">
        <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">
              Product A Name or ID
            </label>
            <div className="relative">
              <input
                type="text"
                value={product1Input}
                onChange={(e) => handleInputChange(e.target.value, 'product1')}
                onFocus={() => setShowSuggestions1(suggestions1.length > 0)}
                placeholder="e.g., Granola, ABC, or prod_001"
                className="w-full border-2 border-gray-200 rounded-xl px-4 py-3 focus:ring-2 focus:ring-purple-500 focus:border-transparent outline-none"
              />
              {showSuggestions1 && suggestions1.length > 0 && (
                <div className="absolute z-10 w-full bg-white border border-gray-200 rounded-xl mt-1 shadow-lg max-h-48 overflow-y-auto">
                  {suggestions1.map((product) => (
                    <div
                      key={product.id}
                      className="px-4 py-2 hover:bg-purple-50 cursor-pointer flex items-center justify-between"
                      onClick={() => selectSuggestion(product, 'product1')}
                    >
                      <span>{product.name}</span>
                      <span className="text-xs text-gray-400">{product.id}</span>
                    </div>
                  ))}
                </div>
              )}
            </div>
            <p className="text-xs text-gray-400 mt-1">Start typing to see suggestions</p>
          </div>
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">
              Product B Name or ID
            </label>
            <div className="relative">
              <input
                type="text"
                value={product2Input}
                onChange={(e) => handleInputChange(e.target.value, 'product2')}
                onFocus={() => setShowSuggestions2(suggestions2.length > 0)}
                placeholder="e.g., Protein, Shake, or prod_003"
                className="w-full border-2 border-gray-200 rounded-xl px-4 py-3 focus:ring-2 focus:ring-purple-500 focus:border-transparent outline-none"
              />
              {showSuggestions2 && suggestions2.length > 0 && (
                <div className="absolute z-10 w-full bg-white border border-gray-200 rounded-xl mt-1 shadow-lg max-h-48 overflow-y-auto">
                  {suggestions2.map((product) => (
                    <div
                      key={product.id}
                      className="px-4 py-2 hover:bg-purple-50 cursor-pointer flex items-center justify-between"
                      onClick={() => selectSuggestion(product, 'product2')}
                    >
                      <span>{product.name}</span>
                      <span className="text-xs text-gray-400">{product.id}</span>
                    </div>
                  ))}
                </div>
              )}
            </div>
            <p className="text-xs text-gray-400 mt-1">Start typing to see suggestions</p>
          </div>
        </div>

        <div className="mt-4 bg-blue-50 border border-blue-200 p-3 rounded-xl">
          <p className="text-sm text-blue-700">
            💡 <strong>Tip:</strong> Start typing any product name - suggestions will appear automatically!
          </p>
        </div>

        <button
          onClick={handleCompare}
          disabled={loading || searching}
          className="btn-primary w-full mt-4 disabled:opacity-50"
        >
          {searching ? '🔍 Searching...' : loading ? '⚔️ Comparing...' : '⚔️ Battle Products'}
        </button>

        {error && (
          <div className="mt-4 bg-red-50 border border-red-200 text-red-600 p-4 rounded-xl flex items-start gap-2">
            <span className="text-lg">⚠️</span>
            <span>{error}</span>
          </div>
        )}
      </div>

      {/* Results */}
      {loading && <LoadingSpinner message="⚔️ Comparing products..." />}

      {comparison && (
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          className="space-y-6"
        >
          {/* Winner Banner */}
          <div className={`text-center p-8 rounded-3xl border-2 ${
            comparison.winner === 'product_a' 
              ? 'bg-gradient-to-br from-green-50 to-emerald-50 border-green-200' 
              : comparison.winner === 'product_b'
              ? 'bg-gradient-to-br from-blue-50 to-cyan-50 border-blue-200'
              : 'bg-gradient-to-br from-yellow-50 to-amber-50 border-yellow-200'
          }`}>
            <div className={`text-4xl font-bold ${getWinnerColor(comparison.winner)}`}>
              {getWinnerBadge(comparison.winner)}
            </div>
            <div className="flex justify-center gap-12 mt-3 text-sm text-gray-600">
              <span>Product A: <strong>{comparison.product_a.score}/100</strong></span>
              <span>Product B: <strong>{comparison.product_b.score}/100</strong></span>
            </div>
          </div>

          {/* Comparison Table */}
          <div className="bg-white rounded-3xl shadow-2xl p-8 overflow-x-auto">
            <table className="w-full">
              <thead>
                <tr className="bg-gradient-to-r from-purple-50 to-indigo-50 rounded-xl">
                  <th className="p-4 text-left text-sm font-semibold text-gray-600">Metric</th>
                  <th className="p-4 text-center text-sm font-semibold text-gray-600">
                    {comparison.product_a.name || 'Product A'}
                  </th>
                  <th className="p-4 text-center text-sm font-semibold text-gray-600">
                    {comparison.product_b.name || 'Product B'}
                  </th>
                  <th className="p-4 text-center text-sm font-semibold text-gray-600">Winner</th>
                </tr>
              </thead>
              <tbody>
                {comparison.metrics?.map((metric, index) => (
                  <tr key={index} className="border-b border-gray-100 hover:bg-gray-50 transition-colors">
                    <td className="p-4 font-medium text-gray-700">{metric.label}</td>
                    <td className={`p-4 text-center font-semibold ${
                      metric.a > metric.b ? 'text-green-600' : 'text-gray-600'
                    }`}>
                      {metric.a}
                    </td>
                    <td className={`p-4 text-center font-semibold ${
                      metric.b > metric.a ? 'text-blue-600' : 'text-gray-600'
                    }`}>
                      {metric.b}
                    </td>
                    <td className="p-4 text-center text-xl">
                      {metric.a > metric.b ? '🏆' : 
                       metric.b > metric.a ? '🏆' : 
                       '🤝'}
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>

          {/* Action Buttons */}
          <div className="flex flex-wrap gap-4 justify-center">
            <button
              onClick={handleCompare}
              className="btn-secondary"
            >
              🔄 Re-compare
            </button>
            <button
              onClick={() => navigate(`/results/${comparison.product_a.id}`)}
              className="btn-primary"
            >
              🔍 View Product A
            </button>
            <button
              onClick={() => navigate(`/results/${comparison.product_b.id}`)}
              className="btn-primary"
            >
              🔍 View Product B
            </button>
          </div>
        </motion.div>
      )}
    </motion.div>
  );
}

export default Compare;