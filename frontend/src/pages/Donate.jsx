import React from 'react';
import DonationForm from '../components/features/DonationForm';

function Donate() {
  return (
    <div className="pt-24 max-w-4xl mx-auto px-4">
      <div className="text-center mb-8">
        <h1 className="text-4xl font-bold text-purple-600">🍽️ Food Rescue Network</h1>
        <p className="text-gray-500 mt-2">Donate surplus food to those in need</p>
      </div>
      <DonationForm />
    </div>
  );
}

export default Donate;