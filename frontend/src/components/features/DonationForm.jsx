import React, { useState, useEffect } from 'react';
import { createDonation, getNGOs } from '../../utils/api';

function DonationForm() {
  const [foodItems, setFoodItems] = useState('');
  const [quantity, setQuantity] = useState(0);
  const [loading, setLoading] = useState(false);
  const [donationResult, setDonationResult] = useState(null);
  const [matches, setMatches] = useState([]);
  const [showNGOs, setShowNGOs] = useState(false);
  const [userLocation, setUserLocation] = useState('Getting location...');
  const [locationError, setLocationError] = useState(null);
  const [allNgos, setAllNgos] = useState([]);
  const [error, setError] = useState(null);

  useEffect(() => {
    const fetchNGOs = async () => {
      try {
        const result = await getNGOs();
        console.log('📋 NGOs loaded:', result);
        if (result && result.ngos) {
          setAllNgos(result.ngos);
        }
      } catch (error) {
        console.error('Failed to fetch NGOs:', error);
      }
    };
    fetchNGOs();
  }, []);

  const getLocation = () => {
    return new Promise((resolve, reject) => {
      if (!navigator.geolocation) {
        reject(new Error('Geolocation is not supported'));
        return;
      }
      navigator.geolocation.getCurrentPosition(resolve, reject, {
        enableHighAccuracy: true,
        timeout: 10000,
        maximumAge: 0
      });
    });
  };

  const getLocationName = async (lat, lng) => {
    try {
      const response = await fetch(
        `https://nominatim.openstreetmap.org/reverse?format=json&lat=${lat}&lon=${lng}&zoom=10`
      );
      const data = await response.json();
      if (data && data.display_name) {
        const address = data.address;
        return address.city || address.town || address.village || address.suburb || 'Your Location';
      }
      return 'Your Location';
    } catch (error) {
      return 'Your Location';
    }
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError(null);
    
    if (!foodItems || !quantity || quantity <= 0) {
      setError('Please fill all fields correctly');
      return;
    }

    setLoading(true);
    setDonationResult(null);
    setMatches([]);
    setLocationError(null);

    try {
      let userLat = 22.3039;
      let userLng = 70.8022;
      let locationName = 'Rajkot';

      try {
        const position = await getLocation();
        userLat = position.coords.latitude;
        userLng = position.coords.longitude;
        locationName = await getLocationName(userLat, userLng);
        setUserLocation(locationName);
      } catch (error) {
        setLocationError('Location access denied. Using Rajkot as default.');
        setUserLocation('Rajkot (Default)');
      }

      const foodItemsList = foodItems.split(',').map(item => item.trim());
      
      const donationData = {
        food_items: foodItemsList.map(item => ({ 
          name: item, 
          type: 'cooked' 
        })),
        quantity: quantity,
        donor_id: 'hotel_001',
        donor_type: 'hotel',
        quality_score: 85,
        lat: userLat,
        lng: userLng,
        location: locationName
      };

      console.log('📤 Sending donation data:', donationData);

      const result = await createDonation(donationData);

      console.log('📦 Donation result:', result);

      if (result && result.success) {
        setDonationResult(result);
        if (result.matches && result.matches.length > 0) {
          setMatches(result.matches);
          setShowNGOs(true);
        } else {
          setError('No NGOs found near your location. Try increasing the quantity or adding more food items.');
        }
      } else {
        setError(result?.message || 'Failed to create donation. Please try again.');
      }
    } catch (error) {
      console.error('Donation error:', error);
      setError(error.response?.data?.detail || error.message || 'Failed to create donation. Please try again.');
    }

    setLoading(false);
  };

  const getNGOTypeLabel = (type) => {
    const types = {
      'orphanage': '👶 Orphanage',
      'old_age_home': '👴 Old Age Home',
      'shelter': '🏠 Shelter',
      'food_bank': '🏪 Food Bank'
    };
    return types[type] || type;
  };

  const getNGOTypeEmoji = (type) => {
    const types = {
      'orphanage': '👶',
      'old_age_home': '👴',
      'shelter': '🏠',
      'food_bank': '🏪'
    };
    return types[type] || '🏥';
  };

  const getMatchColor = (score) => {
    if (score >= 80) return 'border-l-4 border-l-green-500 bg-green-50';
    if (score >= 60) return 'border-l-4 border-l-yellow-500 bg-yellow-50';
    return 'border-l-4 border-l-gray-300 bg-gray-50';
  };

  const getMatchBadge = (score) => {
    if (score >= 80) return 'bg-green-500 text-white';
    if (score >= 60) return 'bg-yellow-500 text-white';
    return 'bg-gray-400 text-white';
  };

  return (
    <div className="bg-white rounded-2xl shadow-xl p-8">
      <h2 className="text-2xl font-bold text-gray-800 mb-2">🍽️ Donate Food</h2>
      <p className="text-gray-500 text-sm mb-6">Donate surplus food to those in need</p>
      
      <div className="mb-4 p-3 bg-blue-50 border border-blue-200 rounded-xl">
        <div className="flex items-center gap-2">
          <span className="text-lg">📍</span>
          <div>
            <p className="text-sm font-medium text-blue-700">Your Location</p>
            <p className="text-xs text-blue-600">{userLocation}</p>
            {locationError && (
              <p className="text-xs text-red-500 mt-1">⚠️ {locationError}</p>
            )}
          </div>
        </div>
      </div>
      
      <form onSubmit={handleSubmit} className="space-y-4">
        <div>
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Food Items <span className="text-red-500">*</span>
          </label>
          <input 
            type="text" 
            className="w-full border-2 border-gray-200 rounded-xl px-4 py-3 focus:ring-2 focus:ring-purple-500 focus:border-transparent outline-none"
            placeholder="e.g., Cooked Rice, Vegetable Curry, Bread"
            value={foodItems}
            onChange={(e) => setFoodItems(e.target.value)}
            required
          />
          <p className="text-xs text-gray-400 mt-1">Separate multiple items with commas</p>
        </div>
        
        <div>
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Quantity (kg) <span className="text-red-500">*</span>
          </label>
          <input 
            type="number" 
            min="0.1"
            step="0.5"
            className="w-full border-2 border-gray-200 rounded-xl px-4 py-3 focus:ring-2 focus:ring-purple-500 focus:border-transparent outline-none"
            placeholder="Enter quantity in kg"
            value={quantity}
            onChange={(e) => setQuantity(parseFloat(e.target.value))}
            required
          />
        </div>

        {error && (
          <div className="bg-red-50 border border-red-200 text-red-600 p-3 rounded-xl text-sm">
            ⚠️ {typeof error === 'string' ? error : error?.message || 'Something went wrong'}
          </div>
        )}

        <div className="bg-purple-50 border border-purple-200 rounded-xl p-3">
          <p className="text-sm text-purple-700 flex items-center gap-2">
            <span>📍</span>
            <span>NGOs will be matched based on your location</span>
          </p>
        </div>
        
        <button 
          type="submit"
          disabled={loading}
          className="w-full bg-gradient-to-r from-purple-600 to-indigo-600 text-white py-4 rounded-xl font-semibold hover:from-purple-700 hover:to-indigo-700 transition-all shadow-lg hover:shadow-xl disabled:opacity-50 disabled:cursor-not-allowed"
        >
          {loading ? (
            <span className="flex items-center justify-center gap-2">
              <svg className="animate-spin h-5 w-5 text-white" viewBox="0 0 24 24">
                <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4" fill="none"/>
                <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"/>
              </svg>
              Finding NGOs...
            </span>
          ) : (
            '🍽️ Donate Now'
          )}
        </button>
      </form>

      {donationResult && (
        <div className="mt-6 bg-green-50 border border-green-200 p-4 rounded-xl">
          <p className="text-green-700 font-medium">✅ Donation created! NGOs have been notified.</p>
          <div className="mt-2 text-sm text-green-600">
            <p>📦 Donation ID: {donationResult.donation_id}</p>
            <p>📊 Quantity: {donationResult.donation?.quantity || quantity} kg</p>
            <p>📋 Items: {foodItems}</p>
            <p>📍 Location: {userLocation}</p>
          </div>
        </div>
      )}

      {showNGOs && matches && matches.length > 0 && (
        <div className="mt-6">
          <h3 className="font-semibold text-gray-800 mb-3 flex items-center gap-2">
            🏥 {matches.length} NGOs Matched Near {userLocation}
          </h3>
          <div className="space-y-3">
            {matches.map((match, index) => (
              <div 
                key={index} 
                className={`border rounded-xl p-4 ${getMatchColor(match.match_score)}`}
              >
                <div className="flex items-start justify-between">
                  <div className="flex-1">
                    <div className="flex items-center gap-2 flex-wrap">
                      <span className="text-xl">{getNGOTypeEmoji(match.ngo.type)}</span>
                      <span className="font-semibold text-gray-800">{match.ngo.name}</span>
                      <span className="text-xs px-2 py-0.5 bg-purple-100 text-purple-700 rounded-full">
                        {getNGOTypeLabel(match.ngo.type)}
                      </span>
                    </div>
                    <div className="mt-2 grid grid-cols-1 md:grid-cols-2 gap-1 text-sm">
                      <div className="flex items-center gap-1">
                        <span className="text-gray-500">📍 Distance:</span>
                        <span className="font-medium">{match.distance} km</span>
                      </div>
                      <div className="flex items-center gap-1">
                        <span className="text-gray-500">📊 Match:</span>
                        <span className="font-medium">{match.match_score}%</span>
                      </div>
                      <div className="flex items-center gap-1">
                        <span className="text-gray-500">👥 Capacity:</span>
                        <span className="font-medium">{match.ngo.capacity} people</span>
                      </div>
                      <div className="flex items-center gap-1">
                        <span className="text-gray-500">📞 Contact:</span>
                        <span className="font-medium">{match.ngo.contact}</span>
                      </div>
                    </div>
                    <div className="mt-2 flex flex-wrap gap-1">
                      <span className="text-xs bg-gray-100 px-2 py-0.5 rounded-full text-gray-600">
                        Preferences: {match.ngo.food_preferences.join(', ')}
                      </span>
                    </div>
                  </div>
                  <div className="text-center ml-3 flex-shrink-0">
                    <div className={`text-2xl font-bold px-3 py-1 rounded-lg ${getMatchBadge(match.match_score)}`}>
                      {match.match_score}%
                    </div>
                    <div className="text-xs text-gray-400 mt-1">Match</div>
                  </div>
                </div>
              </div>
            ))}
          </div>
        </div>
      )}

      {allNgos.length > 0 && (
        <div className="mt-4">
          <button
            onClick={() => setShowNGOs(!showNGOs)}
            className="text-sm text-purple-600 hover:text-purple-700 font-medium"
          >
            {showNGOs ? '🔼 Hide All NGOs' : '🔽 Show All NGOs'}
          </button>
        </div>
      )}
    </div>
  );
}

export default DonationForm;