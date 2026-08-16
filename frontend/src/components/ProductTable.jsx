import React, { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import { searchProducts } from '../utils/api';

function ProductTable() {
  const [products, setProducts] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    fetchProducts();
  }, []);

  const fetchProducts = async () => {
    setLoading(true);
    setError(null);
    try {
      const data = await searchProducts('');
      setProducts(data.products || []);
    } catch (err) {
      console.error('Error fetching products:', err);
      setError('Failed to load products');
    } finally {
      setLoading(false);
    }
  };

  const getStatusBadge = (score) => {
    if (score >= 80) return { label: 'EXCELLENT', color: 'bg-green-100 text-green-700' };
    if (score >= 65) return { label: 'GOOD', color: 'bg-blue-100 text-blue-700' };
    if (score >= 50) return { label: 'FAIR', color: 'bg-yellow-100 text-yellow-700' };
    if (score >= 35) return { label: 'POOR', color: 'bg-orange-100 text-orange-700' };
    return { label: 'CONCERNING', color: 'bg-red-100 text-red-700' };
  };

  if (loading) {
    return (
      <div className="bg-white rounded-2xl shadow-sm border border-gray-100 p-6">
        <div className="flex flex-col justify-center items-center py-10 space-y-3">
          <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-purple-600"></div>
          <div className="text-gray-400 text-sm">Loading products...</div>
        </div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="bg-white rounded-2xl shadow-sm border border-gray-100 p-6">
        <div className="text-red-500 text-center py-6 text-sm">{error}</div>
      </div>
    );
  }

  if (products.length === 0) {
    return (
      <div className="bg-white rounded-2xl shadow-sm border border-gray-100 p-6">
        <div className="text-gray-400 text-center py-10 text-sm">No products found</div>
      </div>
    );
  }

  return (
    <div className="bg-white rounded-2xl shadow-sm border border-gray-100 p-5">
      <div className="flex items-center justify-between mb-4">
        <div className="flex items-center space-y-0.5">
          <h3 className="text-lg font-semibold text-gray-800 flex items-center gap-2">
            <span>📦</span> Product Database
          </h3>
        </div>
        <span className="text-xs font-semibold px-2 py-0.5 bg-purple-50 text-purple-600 rounded-full">
          {products.length} {products.length === 1 ? 'product' : 'products'}
        </span>
      </div>
      
      <div className="overflow-x-auto">
        <table className="w-full text-left border-collapse min-w-[500px]">
          <thead>
            <tr className="border-b border-gray-100">
              <th className="pb-3 text-xs font-semibold uppercase tracking-wider text-gray-400">Product</th>
              <th className="pb-3 text-xs font-semibold uppercase tracking-wider text-gray-400">Score</th>
              <th className="pb-3 text-xs font-semibold uppercase tracking-wider text-gray-400">Status</th>
              <th className="pb-3 text-xs font-semibold uppercase tracking-wider text-gray-400 text-center">Ingredients</th>
              <th className="pb-3 text-xs font-semibold uppercase tracking-wider text-gray-400 text-center">Allergens</th>
              <th className="pb-3 text-xs font-semibold uppercase tracking-wider text-gray-400 text-center">Claims</th>
              <th className="pb-3 text-xs font-semibold uppercase tracking-wider text-gray-400 text-right">Action</th>
            </tr>
          </thead>
          <tbody className="divide-y divide-gray-50">
            {products.map((product) => {
              const score = product.integrity_score || 0;
              const badge = getStatusBadge(score);
              return (
                <tr key={product.id} className="hover:bg-gray-50/50 transition-colors group">
                  <td className="py-3 text-sm">
                    <div className="font-semibold text-gray-800 group-hover:text-purple-700 transition-colors">
                      {product.name}
                    </div>
                    {product.brand && (
                      <div className="text-xs text-gray-400 font-medium">
                        {product.brand}
                      </div>
                    )}
                  </td>
                  <td className="py-3 text-sm font-bold text-gray-700">
                    {score}
                  </td>
                  <td className="py-3">
                    <span className={`inline-flex px-2 py-0.5 rounded-full text-[10px] font-bold tracking-wide ${badge.color}`}>
                      {badge.label}
                    </span>
                  </td>
                  <td className="py-3 text-sm text-gray-500 text-center">
                    {product.ingredients?.length || 0}
                  </td>
                  <td className="py-3 text-sm text-gray-500 text-center">
                    {product.allergens?.length || 0}
                  </td>
                  <td className="py-3 text-sm text-gray-500 text-center">
                    {product.claims?.length || 0}
                  </td>
                  <td className="py-3 text-right">
                    <Link
                      to={`/results/${product.id}`}
                      className="inline-flex bg-purple-50 text-purple-600 hover:bg-purple-600 hover:text-white px-3 py-1 rounded-lg text-xs font-semibold transition duration-150 shadow-sm hover:shadow"
                    >
                      View
                    </Link>
                  </td>
                </tr>
              );
            })}
          </tbody>
        </table>
      </div>
    </div>
  );
}

export default ProductTable;
