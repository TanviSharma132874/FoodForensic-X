import React, { useState, useEffect } from 'react';
import { useParams, Link } from 'react-router-dom';
import { motion } from 'framer-motion';
import { getProduct, investigateProduct } from '../utils/api';
import InvestigationReport from '../components/InvestigationReport';
import LoadingSpinner from '../components/LoadingSpinner';

function Results() {
  const { id } = useParams();
  const [product, setProduct] = useState(null);
  const [investigation, setInvestigation] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    loadData();
  }, [id]);

  const loadData = async () => {
    setLoading(true);
    setError(null);
    try {
      console.log(`📦 Loading product: ${id}`);
      
      // Get product data
      const productData = await getProduct(id);
      console.log('✅ Product data:', productData);
      
      // Get investigation data
      const investData = await investigateProduct(id);
      console.log('✅ Investigation data:', investData);
      
      setProduct(productData);
      setInvestigation(investData);
    } catch (err) {
      console.error('❌ Error loading data:', err);
      setError('Failed to load product data. Please try again.');
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return <LoadingSpinner message="🔍 Loading product data..." />;
  }

  if (error) {
    return (
      <div className="text-center py-12">
        <div className="text-6xl mb-4">😕</div>
        <h2 className="text-2xl font-bold text-gray-800">{error}</h2>
        <p className="text-gray-500 mt-2">Product ID: {id}</p>
        <Link to="/" className="inline-block bg-purple-600 text-white px-6 py-3 rounded-xl font-semibold hover:bg-purple-700 transition mt-4">
          ← Back to Home
        </Link>
      </div>
    );
  }

  if (!product || !investigation) {
    return (
      <div className="text-center py-12">
        <div className="text-6xl mb-4">🔍</div>
        <h2 className="text-2xl font-bold text-gray-800">No data found</h2>
        <p className="text-gray-500 mt-2">Product ID: {id}</p>
        <Link to="/" className="inline-block bg-purple-600 text-white px-6 py-3 rounded-xl font-semibold hover:bg-purple-700 transition mt-4">
          ← Scan a Product
        </Link>
      </div>
    );
  }

  return (
    <motion.div
      initial={{ opacity: 0 }}
      animate={{ opacity: 1 }}
      className="pt-20 pb-12"
    >
      <div className="max-w-7xl mx-auto px-4">
        <div className="flex items-center justify-between mb-6">
          <h1 className="text-2xl font-bold text-gray-800">🔎 Investigation Report</h1>
          <Link to="/" className="text-purple-600 hover:text-purple-700 font-medium">
            ← New Scan
          </Link>
        </div>

        <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
          <div className="lg:col-span-2">
            <InvestigationReport product={product} investigation={investigation} />
          </div>

          <div className="space-y-6">
            <div className="bg-white rounded-2xl shadow-xl p-6">
              <h3 className="font-semibold text-gray-700 mb-4">⚡ Quick Actions</h3>
              <div className="space-y-3">
                <Link 
                  to={`/compare/${id}`}
                  className="block w-full text-center bg-purple-100 text-purple-700 px-4 py-3 rounded-xl hover:bg-purple-200 transition font-medium"
                >
                  ⚔️ Compare with another product
                </Link>
                <button 
                  onClick={loadData}
                  className="block w-full text-center bg-gray-100 text-gray-700 px-4 py-3 rounded-xl hover:bg-gray-200 transition font-medium"
                >
                  🔄 Refresh analysis
                </button>
              </div>
            </div>

            {investigation.timeline && investigation.timeline.length > 0 && (
              <div className="bg-white rounded-2xl shadow-xl p-6">
                <h3 className="font-semibold text-gray-700 mb-4">📈 Product Timeline</h3>
                <div className="space-y-3">
                  {investigation.timeline.map((version, index) => (
                    <div key={index} className="border-l-2 border-purple-300 pl-4">
                      <div className="flex items-center justify-between">
                        <span className="font-medium text-sm">Version {version.version || index + 1}</span>
                        <span className="text-xs text-gray-400">
                          {version.date ? new Date(version.date).toLocaleDateString() : 'Recent'}
                        </span>
                      </div>
                      <div className="text-xs text-gray-500 mt-1">
                        📦 {version.ingredients_count || 0} ingredients
                      </div>
                    </div>
                  ))}
                </div>
              </div>
            )}
          </div>
        </div>
      </div>
    </motion.div>
  );
}

export default Results;