import axios from 'axios';

const API_BASE = 'http://localhost:8000/api';

export const api = axios.create({
  baseURL: API_BASE,
  timeout: 60000,
});

// ============================================
// SCAN FUNCTION
// ============================================

export const scanProduct = async (formData) => {
  try {
    const response = await api.post('/scan', formData, {
      headers: {
        'Content-Type': 'multipart/form-data',
      },
    });
    console.log('✅ Scan success:', response.data);
    return response.data;
  } catch (error) {
    console.error('❌ Scan error:', error);
    console.error('Response:', error.response?.data);
    throw error;
  }
};

// ============================================
// PRODUCT FUNCTIONS
// ============================================

export const getProduct = async (id) => {
  try {
    const response = await api.get(`/products/${id}`);
    return response.data;
  } catch (error) {
    console.error('❌ Get product error:', error);
    throw error;
  }
};

export const investigateProduct = async (id) => {
  try {
    const response = await api.get(`/investigate/${id}`);
    return response.data;
  } catch (error) {
    console.error('❌ Investigate error:', error);
    throw error;
  }
};

export const compareProducts = async (id1, id2) => {
  try {
    const response = await api.get(`/investigate/compare/${id1}/${id2}`);
    return response.data;
  } catch (error) {
    console.error('❌ Compare error:', error);
    throw error;
  }
};

export const searchProducts = async (query) => {
  try {
    const response = await api.get(`/products/search?q=${encodeURIComponent(query)}`);
    return response.data;
  } catch (error) {
    console.error('❌ Search error:', error);
    return { products: [] };
  }
};

// ============================================
// DONATION FUNCTIONS - FIXED
// ============================================

export const createDonation = async (data) => {
  try {
    console.log('📤 Sending donation data:', data);
    const response = await api.post('/donations/create', data);
    console.log('✅ Donation response:', response.data);
    return response.data;
  } catch (error) {
    console.error('❌ Donation error:', error);
    console.error('Response data:', error.response?.data);
    throw error;
  }
};

export const getNGOs = async () => {
  try {
    const response = await api.get('/donations/ngos');
    console.log('✅ NGOs loaded:', response.data);
    return response.data;
  } catch (error) {
    console.error('❌ NGO fetch error:', error);
    return { ngos: [] };
  }
};

// ============================================
// AI NUTRITIONIST FUNCTIONS
// ============================================

export const analyzeProduct = async (product) => {
  try {
    const response = await api.post('/nutritionist/analyze', { product });
    return response.data;
  } catch (error) {
    console.error('❌ Analyze error:', error);
    throw error;
  }
};

export const chatWithAI = async (message) => {
  try {
    const response = await api.post('/nutritionist/chat', { message });
    return response.data;
  } catch (error) {
    console.error('Chat error:', error);
    return {
      success: false,
      response: "I'm here to help with your nutrition questions!",
      source: 'error'
    };
  }
};

// ============================================
// SMART SUBSTITUTION FUNCTIONS
// ============================================

export const findSubstitution = async (ingredient) => {
  try {
    const response = await api.post('/substitution/find', { ingredient });
    return response.data;
  } catch (error) {
    console.error('❌ Substitution error:', error);
    throw error;
  }
};

// ============================================
// PRICE TRACKER FUNCTIONS
// ============================================

export const trackPrice = async (product) => {
  try {
    const response = await api.post('/prices/track', { product_name: product });
    return response.data;
  } catch (error) {
    console.error('❌ Price track error:', error);
    throw error;
  }
};

export const getBestDeals = async () => {
  try {
    const response = await api.get('/prices/best-deals');
    return response.data;
  } catch (error) {
    console.error('❌ Best deals error:', error);
    return { deals: [] };
  }
};

// ============================================
// CARBON FOOTPRINT FUNCTIONS
// ============================================

export const calculateCarbon = async (data) => {
  try {
    const response = await api.post('/sustainability/calculate', data);
    return response.data;
  } catch (error) {
    console.error('❌ Carbon calculation error:', error);
    throw error;
  }
};

export default {
  scanProduct,
  getProduct,
  investigateProduct,
  compareProducts,
  searchProducts,
  createDonation,
  getNGOs,
  analyzeProduct,
  chatWithAI,
  findSubstitution,
  trackPrice,
  getBestDeals,
  calculateCarbon,
};