import React from 'react';
import { BrowserRouter, Routes, Route } from 'react-router-dom';
import Navbar from './components/Navbar';
import Home from './pages/Home';
import Results from './pages/Results';
import Scan from './pages/Scan';
import Compare from './pages/Compare';
import Donate from './pages/Donate';
import Nutritionist from './pages/Nutritionist';
import Features from './pages/Features';
import './index.css';

function App() {
  return (
    <BrowserRouter>
      <div className="min-h-screen bg-gradient-to-br from-slate-50 via-white to-purple-50/30">
        <Navbar />
        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/scan" element={<Scan />} />
          <Route path="/results/:id" element={<Results />} />
          <Route path="/compare" element={<Compare />} />
          <Route path="/compare/:id1/:id2" element={<Compare />} />
          <Route path="/donate" element={<Donate />} />
          <Route path="/nutritionist" element={<Nutritionist />} />
          <Route path="/features" element={<Features />} />
        </Routes>
        <footer className="mt-20 border-t border-gray-200/50 bg-white/50 backdrop-blur-sm">
          <div className="max-w-7xl mx-auto px-4 py-8 text-center">
            <p className="text-sm text-gray-500">🔬 FoodForensic X — AI-Powered Food Intelligence</p>
            <p className="text-xs text-gray-400 mt-1">Premium Edition • 2026</p>
          </div>
        </footer>
      </div>
    </BrowserRouter>
  );
}

export default App;