import React, { useState } from 'react';
import { chatWithAI } from '../../utils/api';

function NutritionistChat() {
  const [message, setMessage] = useState('');
  const [response, setResponse] = useState('');
  const [loading, setLoading] = useState(false);
  const [source, setSource] = useState('');

  const handleChat = async () => {
    if (!message.trim()) return;
    
    setLoading(true);
    setResponse('');
    setSource('');
    
    try {
      const result = await chatWithAI(message);
      console.log('Chat result:', result);
      
      if (result.success) {
        setResponse(result.response);
        setSource(result.source || '');
      } else {
        setResponse("I'm here to help with your nutrition questions!");
      }
    } catch (error) {
      console.error('Chat error:', error);
      setResponse("I'm here to help with your nutrition questions!");
    }
    
    setLoading(false);
  };

  const handleKeyPress = (e) => {
    if (e.key === 'Enter') {
      handleChat();
    }
  };

  return (
    <div className="bg-white rounded-2xl shadow-xl p-8">
      <h2 className="text-2xl font-bold text-gray-800 mb-4">🧠 AI Nutritionist</h2>
      <p className="text-gray-500 text-sm mb-4">Ask me anything about nutrition!</p>
      
      <div className="flex gap-2">
        <input 
          type="text" 
          className="flex-1 border-2 border-gray-200 rounded-xl px-4 py-3 focus:ring-2 focus:ring-purple-500 focus:border-transparent outline-none"
          placeholder="Ask about nutrition..."
          value={message}
          onChange={(e) => setMessage(e.target.value)}
          onKeyPress={handleKeyPress}
          disabled={loading}
        />
        <button 
          onClick={handleChat}
          className="bg-gradient-to-r from-purple-600 to-indigo-600 text-white px-6 py-3 rounded-xl font-semibold hover:from-purple-700 hover:to-indigo-700 transition-all shadow-lg hover:shadow-xl disabled:opacity-50"
          disabled={loading}
        >
          {loading ? '⏳' : 'Ask'}
        </button>
      </div>

      {response && (
        <div className="mt-4 bg-purple-50 border border-purple-200 p-4 rounded-xl">
          <p className="text-gray-700 text-sm whitespace-pre-line">{response}</p>
          {source && (
            <p className="text-xs text-gray-400 mt-2">
              Source: {source === 'ollama' ? '🧠 AI' : '📋 Knowledge Base'}
            </p>
          )}
        </div>
      )}
    </div>
  );
}

export default NutritionistChat;