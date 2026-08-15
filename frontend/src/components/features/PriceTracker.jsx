import React, { useState } from 'react';

function PriceTracker() {
  const [product, setProduct] = useState('');
  const [prices, setPrices] = useState(null);

  const handleTrack = () => {
    setPrices({
      product: product,
      stores: {
        'Amazon': Math.round(Math.random() * 100 + 50),
        'BigBasket': Math.round(Math.random() * 100 + 40),
        'Local Store': Math.round(Math.random() * 100 + 60),
        'Flipkart': Math.round(Math.random() * 100 + 45)
      }
    });
  };

  const getBestPrice = () => {
    if (!prices) return null;
    const store = Object.keys(prices.stores).reduce((a, b) => 
      prices.stores[a] < prices.stores[b] ? a : b
    );
    return { store, price: prices.stores[store] };
  };

  const best = prices ? getBestPrice() : null;

  return (
    <div className="bg-white rounded-2xl shadow-xl p-8">
      <h2 className="text-2xl font-bold text-gray-800 mb-4">💰 Price Tracker</h2>
      
      <div className="flex gap-2 mb-4">
        <input 
          type="text" 
          className="flex-1 border-2 border-gray-200 rounded-xl px-4 py-3 focus:ring-2 focus:ring-purple-500 focus:border-transparent outline-none"
          placeholder="Enter product name"
          value={product}
          onChange={(e) => setProduct(e.target.value)}
        />
        <button 
          onClick={handleTrack}
          className="bg-gradient-to-r from-purple-600 to-indigo-600 text-white px-6 py-3 rounded-xl font-semibold hover:from-purple-700 hover:to-indigo-700 transition-all shadow-lg hover:shadow-xl"
        >
          Track
        </button>
      </div>

      {prices && (
        <div className="bg-gray-50 p-4 rounded-lg">
          <p className="font-semibold">{prices.product}</p>
          {Object.entries(prices.stores).map(([store, price]) => (
            <p key={store} className="text-sm flex justify-between">
              <span>{store}</span>
              <span className={price === best?.price ? 'text-green-600 font-bold' : ''}>
                ₹{price}
              </span>
            </p>
          ))}
          {best && (
            <p className="text-sm text-green-600 mt-2">
              ✅ Best: {best.store} at ₹{best.price}
            </p>
          )}
        </div>
      )}
    </div>
  );
}

export default PriceTracker;