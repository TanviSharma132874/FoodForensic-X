import React from 'react';
import SubstitutionFinder from '../components/features/SubstitutionFinder';
import PriceTracker from '../components/features/PriceTracker';
import CarbonTracker from '../components/features/CarbonTracker';

function Features() {
  return (
    <div className="pt-24 max-w-6xl mx-auto px-4">
      <div className="text-center mb-8">
        <h1 className="text-4xl font-bold text-purple-600">✨ Smart Tools</h1>
        <p className="text-gray-500 mt-2">Find alternatives, track prices, save the planet</p>
      </div>
      
      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        <SubstitutionFinder />
        <PriceTracker />
        <CarbonTracker />
      </div>
    </div>
  );
}

export default Features;