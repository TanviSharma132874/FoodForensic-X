import React from 'react';
import NutritionistChat from '../components/features/NutritionistChat';

function Nutritionist() {
  return (
    <div className="pt-24 max-w-4xl mx-auto px-4">
      <div className="text-center mb-8">
        <h1 className="text-4xl font-bold text-purple-600">🧠 AI Nutritionist</h1>
        <p className="text-gray-500 mt-2">Get personalized nutrition advice</p>
      </div>
      <NutritionistChat />
    </div>
  );
}

export default Nutritionist;