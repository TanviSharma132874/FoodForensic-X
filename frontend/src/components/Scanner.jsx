import React, { useState, useRef } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { scanProduct } from '../utils/api';

function Scanner({ onScanComplete }) {
  const [front, setFront] = useState(null);
  const [back, setBack] = useState(null);
  const [frontPreview, setFrontPreview] = useState(null);
  const [backPreview, setBackPreview] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const [progress, setProgress] = useState(0);
  const [dragOver, setDragOver] = useState(null);
  
  const frontRef = useRef(null);
  const backRef = useRef(null);

  const handleFile = (file, type) => {
    if (!file) return;
    if (!file.type.startsWith('image/')) { 
      setError('Please upload an image file'); 
      return; 
    }
    if (file.size > 10 * 1024 * 1024) { 
      setError('Image must be less than 10MB'); 
      return; 
    }

    const reader = new FileReader();
    reader.onload = (e) => {
      if (type === 'front') { 
        setFront(file); 
        setFrontPreview(e.target.result); 
      } else { 
        setBack(file); 
        setBackPreview(e.target.result); 
      }
    };
    reader.readAsDataURL(file);
    setError(null);
  };

  const handleScan = async () => {
    if (!front || !back) { 
      setError('Please upload both front and back images'); 
      return; 
    }

    setLoading(true);
    setError(null);
    setProgress(10);

    try {
      const formData = new FormData();
      formData.append('front_image', front);
      formData.append('back_image', back);
      
      setProgress(40);
      console.log('📤 Sending scan request...');
      
      const result = await scanProduct(formData);
      
      setProgress(100);
      console.log('✅ Scan result:', result);
      
      if (result.success) {
        onScanComplete(result);
      } else {
        setError('Scan failed. Please try again.');
      }
      
    } catch (err) {
      console.error('❌ Scan error:', err);
      setError(err.response?.data?.detail || 'Failed to scan product. Please try again.');
      setProgress(0);
    } finally {
      setLoading(false);
    }
  };

  const resetScanner = () => {
    setFront(null);
    setBack(null);
    setFrontPreview(null);
    setBackPreview(null);
    setError(null);
    setProgress(0);
    if (frontRef.current) frontRef.current.value = '';
    if (backRef.current) backRef.current.value = '';
  };

  // FIXED: Upload zone with proper click handling
  const UploadZone = ({ type, label, icon, preview }) => {
    const inputRef = type === 'front' ? frontRef : backRef;
    
    const handleClick = (e) => {
      e.stopPropagation();
      if (inputRef.current) {
        inputRef.current.click();
      }
    };

    const handleFileChange = (e) => {
      const file = e.target.files[0];
      if (file) {
        handleFile(file, type);
      }
    };

    return (
      <div
        className={`border-2 border-dashed rounded-xl p-8 text-center cursor-pointer transition-all ${
          preview 
            ? 'border-green-400 bg-green-50' 
            : dragOver === type 
              ? 'border-purple-400 bg-purple-50 scale-[1.02]' 
              : 'border-gray-300 hover:border-purple-400 hover:bg-purple-50'
        }`}
        onClick={handleClick}
        onDragOver={(e) => { e.preventDefault(); setDragOver(type); }}
        onDragLeave={() => setDragOver(null)}
        onDrop={(e) => { e.preventDefault(); setDragOver(null); handleFile(e.dataTransfer.files[0], type); }}
      >
        <input 
          ref={inputRef} 
          type="file" 
          accept="image/*" 
          onChange={handleFileChange}
          className="hidden" 
          disabled={loading} 
        />
        {preview ? (
          <div className="space-y-3">
            <img src={preview} alt={label} className="max-h-36 mx-auto object-contain rounded-lg" />
            <p className="text-sm font-medium text-emerald-600">{label} ✓</p>
            <button
              onClick={(e) => {
                e.stopPropagation();
                if (type === 'front') { 
                  setFront(null); 
                  setFrontPreview(null); 
                  if (frontRef.current) frontRef.current.value = '';
                } else { 
                  setBack(null); 
                  setBackPreview(null); 
                  if (backRef.current) backRef.current.value = '';
                }
              }}
              className="text-xs text-red-500 hover:text-red-700 transition"
            >
              Remove
            </button>
          </div>
        ) : (
          <>
            <div className="text-4xl mb-3 text-gray-400">{icon}</div>
            <p className="font-medium text-gray-700">{label}</p>
            <p className="text-sm text-gray-400 mt-1">Click or drag & drop</p>
            <p className="text-xs text-gray-400 mt-2">PNG, JPG, WEBP • Max 10MB</p>
          </>
        )}
      </div>
    );
  };

  return (
    <div className="bg-white rounded-2xl shadow-xl p-8">
      <div className="flex items-center justify-between mb-6">
        <h2 className="text-2xl font-bold text-gray-800">📷 Smart Scanner</h2>
        <span className={`text-xs font-medium ${loading ? 'text-purple-600 animate-pulse' : 'text-gray-400'}`}>
          {loading ? 'Processing...' : 'Ready'}
        </span>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 gap-4 mb-6">
        <UploadZone type="front" label="Front Label" icon="📸" preview={frontPreview} />
        <UploadZone type="back" label="Back Label" icon="📄" preview={backPreview} />
      </div>

      <AnimatePresence>
        {error && (
          <motion.div
            initial={{ opacity: 0, y: -10 }}
            animate={{ opacity: 1, y: 0 }}
            exit={{ opacity: 0, y: -10 }}
            className="bg-red-50 border border-red-200 text-red-600 p-4 rounded-xl mb-6 text-sm"
          >
            ⚠️ {error}
          </motion.div>
        )}
      </AnimatePresence>

      {loading && (
        <div className="mb-6">
          <div className="flex justify-between text-sm text-gray-500 mb-2">
            <span>Analyzing...</span>
            <span className="font-medium text-purple-600">{progress}%</span>
          </div>
          <div className="w-full bg-gray-200 rounded-full h-2 overflow-hidden">
            <motion.div
              initial={{ width: 0 }}
              animate={{ width: `${progress}%` }}
              className="h-full bg-gradient-to-r from-purple-500 to-indigo-600 rounded-full"
            />
          </div>
        </div>
      )}

      <div className="flex flex-col sm:flex-row gap-3">
        <button
          onClick={handleScan}
          disabled={loading || !front || !back}
          className="flex-1 bg-gradient-to-r from-purple-600 to-indigo-600 text-white px-8 py-4 rounded-xl font-semibold hover:from-purple-700 hover:to-indigo-700 transition-all duration-300 shadow-lg hover:shadow-xl disabled:opacity-40 disabled:cursor-not-allowed"
        >
          {loading ? (
            <span className="flex items-center justify-center gap-2">
              <svg className="animate-spin h-5 w-5" viewBox="0 0 24 24">
                <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4" fill="none" />
                <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z" />
              </svg>
              Scanning...
            </span>
          ) : (
            '🔬 Analyze Product'
          )}
        </button>
        <button
          onClick={resetScanner}
          className="px-8 py-4 border-2 border-gray-200 rounded-xl font-semibold text-gray-600 hover:border-gray-300 hover:bg-gray-50 transition-all"
          disabled={loading}
        >
          Reset
        </button>
      </div>

      <div className="mt-4 flex items-center justify-between text-sm text-gray-400">
        <div className="flex items-center gap-2">
          <span className={`w-2 h-2 rounded-full ${front && back ? 'bg-emerald-500' : 'bg-amber-400'}`} />
          <span>{front && back ? '✅ Ready to scan' : '⏳ Upload both images'}</span>
        </div>
        <span>{front && back ? '2/2' : `${front ? 1 : 0}/2`}</span>
      </div>
    </div>
  );
}

export default Scanner;