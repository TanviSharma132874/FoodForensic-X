import React, { useState } from 'react';

const CARBON_DATA = {
  veg: { co2: 1.0, rating: 'A', color: 'bg-green-500' },
  fruit: { co2: 0.8, rating: 'A', color: 'bg-green-500' },
  bread: { co2: 1.2, rating: 'B', color: 'bg-blue-500' },
  chips: { co2: 2.5, rating: 'C', color: 'bg-yellow-500' },
  milk: { co2: 1.8, rating: 'B', color: 'bg-blue-500' },
  meat: { co2: 5.0, rating: 'E', color: 'bg-red-500' },
  default: { co2: 2.0, rating: 'C', color: 'bg-yellow-500' }
};

function CarbonTracker() {
  const [product, setProduct] = useState('');
  const [type, setType] = useState('veg');
  const [result, setResult] = useState(null);

  const handleCalculate = () => {
    const data = CARBON_DATA[type] || CARBON_DATA.default;
    setResult({
      product: product || 'Unknown Product',
      co2: data.co2,
      rating: data.rating,
      color: data.color,
      alternative: type === 'meat' ? 'Plant-based protein' : 'Local seasonal produce'
    });
  };

  return (
    <div className="bg-white rounded-2xl shadow-xl p-8">
      <h2 className="text-2xl font-bold text-gray-800 mb-4">🌍 Carbon Footprint</h2>
      
      <div className="space-y-4 mb-4">
        <input 
          type="text" 
          className="w-full border-2 border-gray-200 rounded-xl px-4 py-3 focus:ring-2 focus:ring-purple-500 focus:border-transparent outline-none"
          placeholder="Product name"
          value={product}
          onChange={(e) => setProduct(e.target.value)}
        />
        <select 
          className="w-full border-2 border-gray-200 rounded-xl px-4 py-3 focus:ring-2 focus:ring-purple-500 focus:border-transparent outline-none"
          value={type}
          onChange={(e) => setType(e.target.value)}
        >
          <option value="veg">Vegetables</option>
          <option value="fruit">Fruits</option>
          <option value="bread">Bread</option>
          <option value="chips">Chips</option>
          <option value="milk">Milk</option>
          <option value="meat">Meat</option>
        </select>
      </div>

      <button 
        onClick={handleCalculate}
        className="w-full bg-gradient-to-r from-purple-600 to-indigo-600 text-white py-3 rounded-xl font-semibold hover:from-purple-700 hover:to-indigo-700 transition-all shadow-lg hover:shadow-xl"
      >
        Calculate Footprint
      </button>

      {result && (
        <div className="mt-4 bg-gray-50 p-4 rounded-lg">
          <div className="flex items-center gap-2 mb-2">
            <span className={`w-4 h-4 rounded-full ${result.color}`}></span>
            <span className="font-semibold">Rating: {result.rating}</span>
          </div>
          <p className="text-sm">CO₂: {result.co2} kg</p>
          <p className="text-sm text-green-600 mt-2">🌱 Eco-alternative: {result.alternative}</p>
        </div>
      )}
    </div>
  );
}

export default CarbonTracker;