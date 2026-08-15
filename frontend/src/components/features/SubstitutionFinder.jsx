import React, { useState } from 'react';

const SUBSTITUTIONS = {
  sugar: [
    { name: 'Stevia', benefits: 'Zero calories, natural' },
    { name: 'Honey', benefits: 'Natural, contains minerals' },
    { name: 'Coconut Sugar', benefits: 'Lower glycemic index' }
  ],
  salt: [
    { name: 'Sea Salt', benefits: 'Contains minerals' },
    { name: 'Himalayan Salt', benefits: 'Rich in minerals' }
  ],
  oil: [
    { name: 'Olive Oil', benefits: 'Heart healthy' },
    { name: 'Avocado Oil', benefits: 'Healthy fats' }
  ]
};

function SubstitutionFinder() {
  const [ingredient, setIngredient] = useState('');
  const [results, setResults] = useState([]);

  const handleFind = () => {
    const found = SUBSTITUTIONS[ingredient.toLowerCase()] || [];
    setResults(found);
  };

  return (
    <div className="bg-white rounded-2xl shadow-xl p-8">
      <h2 className="text-2xl font-bold text-gray-800 mb-4">🔄 Smart Substitution</h2>
      
      <div className="flex gap-2 mb-4">
        <input 
          type="text" 
          className="flex-1 border-2 border-gray-200 rounded-xl px-4 py-3 focus:ring-2 focus:ring-purple-500 focus:border-transparent outline-none"
          placeholder="Enter ingredient (e.g., sugar)"
          value={ingredient}
          onChange={(e) => setIngredient(e.target.value)}
        />
        <button 
          onClick={handleFind}
          className="bg-gradient-to-r from-purple-600 to-indigo-600 text-white px-6 py-3 rounded-xl font-semibold hover:from-purple-700 hover:to-indigo-700 transition-all shadow-lg hover:shadow-xl"
        >
          Find
        </button>
      </div>

      {results.length > 0 && (
        <div>
          <h3 className="font-semibold mb-2">Alternatives for {ingredient}:</h3>
          {results.map((item, i) => (
            <div key={i} className="bg-gray-50 p-3 rounded-lg mb-2">
              <p className="font-medium">{item.name}</p>
              <p className="text-sm text-gray-600">{item.benefits}</p>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}

export default SubstitutionFinder;