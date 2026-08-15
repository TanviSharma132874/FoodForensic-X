import ollama
import json
import logging
import re
import requests

logger = logging.getLogger(__name__)

class OllamaAnalyzer:
    def __init__(self, model="llama3.2:1b"):
        self.model = model
        self.available = self._check_ollama()
        
        if self.available:
            logger.info(f"✅ Ollama connected! Using model: {model}")
        else:
            logger.warning("⚠️ Ollama not available. Using fallback analysis.")
    
    def _check_ollama(self):
        """Check if Ollama is running"""
        try:
            import requests
            response = requests.get("http://localhost:11434/api/tags", timeout=2)
            return response.status_code == 200
        except:
            return False
    
    def analyze_claims(self, text, nutrition_data):
        """Use Ollama to analyze claims from label text"""
        if not self.available:
            return None
        
        prompt = f"""
        You are a food label expert. Analyze this food product label text and extract:
        
        1. All marketing claims (like "Healthy", "Natural", "High Protein", "Low Fat", etc.)
        2. For each claim, rate how well it's supported by the nutrition data (0-100)
        3. Provide evidence for your rating
        4. Status should be: STRONG, GOOD, NEEDS_CONTEXT, or WEAK
        
        Label Text: {text[:2000]}
        
        Nutrition Data: {json.dumps(nutrition_data)}
        
        Return ONLY valid JSON in this exact format:
        {{
            "claims": [
                {{
                    "text": "claim text",
                    "score": 85,
                    "evidence": "why this score",
                    "status": "STRONG"
                }}
            ],
            "summary": "overall analysis summary"
        }}
        """
        
        try:
            response = requests.post(
                "http://localhost:11434/api/chat",
                json={
                    "model": self.model,
                    "messages": [{"role": "user", "content": prompt}],
                    "options": {"temperature": 0.1},
                    "stream": False
                },
                timeout=10
            )
            
            if response.status_code == 200:
                result = response.json()
                content = result.get('message', {}).get('content', '')
                
                json_match = re.search(r'\{.*\}', content, re.DOTALL)
                if json_match:
                    return json.loads(json_match.group())
            return None
            
        except Exception as e:
            logger.error(f"Ollama analysis failed: {e}")
            return None
    
    def enhance_extraction(self, text):
        """Use Ollama to extract product info from raw text"""
        if not self.available:
            return None
        
        prompt = f"""
        Extract product information from this label text:
        
        Text: {text[:2000]}
        
        Return ONLY valid JSON:
        {{
            "product_name": "extracted name",
            "brand": "brand name",
            "ingredients": ["list", "of", "ingredients"],
            "nutrition": {{
                "calories": 0,
                "protein": 0,
                "fat": 0,
                "carbohydrates": 0,
                "sugar": 0,
                "sodium": 0,
                "fiber": 0
            }},
            "claims_found": ["claim1", "claim2"],
            "allergens": ["allergen1", "allergen2"]
        }}
        """
        
        try:
            response = requests.post(
                "http://localhost:11434/api/chat",
                json={
                    "model": self.model,
                    "messages": [{"role": "user", "content": prompt}],
                    "options": {"temperature": 0.1},
                    "stream": False
                },
                timeout=10
            )
            
            if response.status_code == 200:
                result = response.json()
                content = result.get('message', {}).get('content', '')
                
                json_match = re.search(r'\{.*\}', content, re.DOTALL)
                if json_match:
                    return json.loads(json_match.group())
            return None
            
        except Exception as e:
            logger.error(f"Ollama extraction failed: {e}")
            return None
    
    def product_summary(self, product_data):
        """Generate a human-readable product summary"""
        if not self.available:
            return None
        
        prompt = f"""
        Create a concise, professional summary of this food product:
        
        Product: {json.dumps(product_data)}
        
        Include:
        - Product highlights
        - Health assessment
        - Any concerns or warnings
        
        Keep it brief (2-3 sentences).
        """
        
        try:
            response = requests.post(
                "http://localhost:11434/api/chat",
                json={
                    "model": self.model,
                    "messages": [{"role": "user", "content": prompt}],
                    "options": {"temperature": 0.3},
                    "stream": False
                },
                timeout=10
            )
            
            if response.status_code == 200:
                result = response.json()
                return result.get('message', {}).get('content', '')
            return None
            
        except Exception as e:
            logger.error(f"Ollama summary failed: {e}")
            return None
    
    def compare_products(self, product1, product2):
        """Compare two products using Ollama AI"""
        if not self.available:
            return None
        
        prompt = f"""
        Compare these two food products and determine which is healthier.
        Be specific and provide clear reasoning.
        
        Product 1: {json.dumps(product1)}
        Product 2: {json.dumps(product2)}
        
        Consider:
        - Calories (lower is better)
        - Protein (higher is better)
        - Fat (lower is better)
        - Sugar (lower is better)
        - Sodium (lower is better)
        - Fiber (higher is better)
        - Natural ingredients (better)
        - Additives (worse)
        
        Return ONLY valid JSON:
        {{
            "winner": "product1" or "product2",
            "reason": "clear explanation why one is healthier",
            "score_1": 0-100,
            "score_2": 0-100,
            "comparison": [
                {{"metric": "calories", "product1": 0, "product2": 0, "better": "product1"}},
                {{"metric": "protein", "product1": 0, "product2": 0, "better": "product2"}}
            ]
        }}
        """
        
        try:
            response = requests.post(
                "http://localhost:11434/api/generate",
                json={
                    "model": self.model,
                    "prompt": prompt,
                    "stream": False,
                    "options": {"temperature": 0.1, "num_predict": 500}
                },
                timeout=15
            )
            
            if response.status_code == 200:
                result = response.json()
                content = result.get('response', '')
                
                import re
                json_match = re.search(r'\{.*\}', content, re.DOTALL)
                if json_match:
                    return json.loads(json_match.group())
            return None
            
        except Exception as e:
            logger.error(f"AI comparison failed: {e}")
            return None