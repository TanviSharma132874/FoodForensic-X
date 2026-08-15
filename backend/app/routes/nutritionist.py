from fastapi import APIRouter
import requests
import json
import logging

router = APIRouter(prefix="/nutritionist", tags=["Nutritionist"])
logger = logging.getLogger(__name__)

@router.post("/chat")
async def chat_with_ai(data: dict):
    try:
        message = data.get('message', '')
        
        logger.info(f"📝 Question: {message}")
        
        # Try Ollama
        try:
            response = requests.post(
                "http://localhost:11434/api/generate",
                json={
                    "model": "llama3.2:1b",
                    "prompt": f"You are a professional nutritionist. Answer this question concisely and helpfully in 2-3 sentences: {message}",
                    "stream": False,
                    "options": {
                        "temperature": 0.7,
                        "num_predict": 200
                    }
                },
                timeout=15
            )
            
            logger.info(f"📥 Ollama status: {response.status_code}")
            
            if response.status_code == 200:
                result = response.json()
                ai_response = result.get('response', '').strip()
                if ai_response:
                    logger.info(f"✅ Ollama response: {ai_response[:100]}...")
                    return {
                        'success': True,
                        'response': ai_response,
                        'source': 'ollama'
                    }
                else:
                    logger.warning("⚠️ Empty response from Ollama")
            else:
                logger.error(f"❌ Ollama error: {response.status_code}")
                
        except Exception as e:
            logger.error(f"❌ Ollama error: {e}")
        
        # Fallback responses
        responses = {
            "protein": "The recommended daily protein intake is 0.8g per kg of body weight. For a 70kg person, that's about 56g per day. Good sources include chicken, fish, eggs, legumes, and nuts.",
            "sugar": "Sugar is fine in moderation. The WHO recommends less than 25g (6 teaspoons) of added sugar per day. Natural sugars from fruits are healthier.",
            "heart": "For heart health, eat omega-3 rich foods like salmon and walnuts, fiber-rich foods like oats and beans, and antioxidants from berries and dark chocolate.",
            "weight": "For weight management, focus on protein, fiber, and healthy fats. Eat whole foods, control portions, and stay active.",
            "vitamin": "Vitamins are essential nutrients. Eat a variety of colorful fruits and vegetables to get all essential vitamins.",
            "carbs": "Carbohydrates are essential for energy. Choose complex carbs like whole grains, oats, and sweet potatoes over simple sugars.",
            "default": "I recommend eating a balanced diet with fruits, vegetables, whole grains, and lean proteins. Stay hydrated and limit processed foods."
        }
        
        response_text = responses['default']
        for key in responses:
            if key in message.lower():
                response_text = responses[key]
                break
        
        logger.info(f"📋 Using fallback response")
        return {
            'success': True,
            'response': response_text,
            'source': 'fallback'
        }
        
    except Exception as e:
        logger.error(f"❌ Error: {e}")
        return {
            'success': True,
            'response': "I'm here to help with your nutrition questions!",
            'source': 'error'
        }