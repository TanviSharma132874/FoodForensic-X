import React from 'react';
import { useNavigate } from 'react-router-dom';
import { motion } from 'framer-motion';
import Scanner from '../components/Scanner';

function Scan() {
  const navigate = useNavigate();
  return (
    <div className="pt-20 pb-12">
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        className="max-w-4xl mx-auto"
      >
        <div className="text-center mb-10">
          <div className="text-4xl mb-3">📷</div>
          <h1 className="text-3xl font-bold text-[#1a1a2e]">Scan Product</h1>
          <p className="text-[#8b8ba3] mt-1">Upload front and back label images</p>
        </div>
        <Scanner onScanComplete={(result) => navigate(`/results/${result.product_id}`)} />
      </motion.div>
    </div>
  );
}

export default Scan;