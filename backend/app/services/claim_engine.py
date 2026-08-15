import re

class ClaimEngine:
    def __init__(self):
        self.claim_patterns = {
            'high_protein': {
                'patterns': ['high protein', 'protein rich'],
                'threshold': 10,
                'nutrition_key': 'protein',
                'description': 'High protein claim'
            },
            'low_fat': {
                'patterns': ['low fat', 'fat free'],
                'threshold': 3,
                'nutrition_key': 'fat',
                'description': 'Low fat claim'
            },
            'low_sugar': {
                'patterns': ['low sugar', 'no sugar', 'sugar free'],
                'threshold': 5,
                'nutrition_key': 'sugar',
                'description': 'Low sugar claim'
            },
            'high_fiber': {
                'patterns': ['high fiber', 'rich in fiber'],
                'threshold': 5,
                'nutrition_key': 'fiber',
                'description': 'High fiber claim'
            },
            'low_sodium': {
                'patterns': ['low sodium', 'low salt'],
                'threshold': 140,
                'nutrition_key': 'sodium',
                'description': 'Low sodium claim'
            },
            'gluten_free': {
                'patterns': ['gluten free', 'no gluten'],
                'threshold': None,
                'nutrition_key': None,
                'description': 'Gluten free claim'
            },
            'natural': {
                'patterns': ['natural', 'all natural'],
                'threshold': None,
                'nutrition_key': None,
                'description': 'Natural claim'
            },
            'organic': {
                'patterns': ['organic', 'certified organic'],
                'threshold': None,
                'nutrition_key': None,
                'description': 'Organic claim'
            },
            'no_preservatives': {
                'patterns': ['no preservatives', 'no artificial preservatives'],
                'threshold': None,
                'nutrition_key': None,
                'description': 'No preservatives claim'
            },
            'no_msg': {
                'patterns': ['no msg', 'no monosodium glutamate'],
                'threshold': None,
                'nutrition_key': None,
                'description': 'No MSG claim'
            }
        }
    
    def _safe_float(self, value):
        if value is None:
            return 0.0
        if isinstance(value, (int, float)):
            return float(value)
        if isinstance(value, str):
            cleaned = ''.join(c for c in value if c.isdigit() or c == '.' or c == '-')
            if cleaned and cleaned not in ['-', '.']:
                try:
                    return float(cleaned)
                except ValueError:
                    return 0.0
        return 0.0
    
    def evaluate_claim(self, claim_text, nutrition_data, ingredients=None):
        claim_text_lower = claim_text.lower()
        
        claim_type = None
        for key, data in self.claim_patterns.items():
            if any(pattern in claim_text_lower for pattern in data['patterns']):
                claim_type = key
                break
        
        if not claim_type:
            return {
                'text': claim_text,
                'score': 50,
                'evidence': 'Unrecognized claim type - requiring manual verification',
                'status': 'NEEDS_CONTEXT'
            }
        
        claim_data = self.claim_patterns[claim_type]
        
        if claim_data['nutrition_key'] and claim_data['nutrition_key'] in nutrition_data:
            value = self._safe_float(nutrition_data[claim_data['nutrition_key']])
            threshold = claim_data['threshold']
            
            if threshold is not None:
                if claim_type in ['low_fat', 'low_sugar', 'low_sodium']:
                    if value <= threshold:
                        score = 85
                        status = 'STRONG'
                        evidence = f"{claim_data['nutrition_key']}: {value}g/mg (meets {threshold}g/mg threshold)"
                    else:
                        score = 35
                        status = 'WEAK'
                        evidence = f"{claim_data['nutrition_key']}: {value}g/mg (exceeds {threshold}g/mg threshold)"
                else:
                    if value >= threshold:
                        score = 85
                        status = 'STRONG'
                        evidence = f"{claim_data['nutrition_key']}: {value}g/mg (meets {threshold}g/mg threshold)"
                    else:
                        score = 35
                        status = 'WEAK'
                        evidence = f"{claim_data['nutrition_key']}: {value}g/mg (below {threshold}g/mg threshold)"
            else:
                score = 60
                status = 'NEEDS_CONTEXT'
                evidence = "No specific nutritional threshold for this claim"
        else:
            score = 50
            status = 'NEEDS_CONTEXT'
            evidence = "No nutrition data available to verify this claim"
        
        return {
            'text': claim_text,
            'score': score,
            'evidence': evidence,
            'status': status,
            'type': claim_type
        }
    
    def analyze_claims(self, claims, nutrition_data, ingredients=None):
        if not claims:
            return {
                'claims': [],
                'overall_score': 50,
                'total_claims': 0,
                'status': 'NO_CLAIMS'
            }
        
        results = []
        for claim in claims:
            if isinstance(claim, str):
                result = self.evaluate_claim(claim, nutrition_data, ingredients)
                results.append(result)
        
        if results:
            valid_scores = [r['score'] for r in results if isinstance(r.get('score'), (int, float))]
            overall_score = sum(valid_scores) / len(valid_scores) if valid_scores else 50
        else:
            overall_score = 50
        
        if overall_score >= 75:
            status = 'STRONG'
        elif overall_score >= 50:
            status = 'NEEDS_CONTEXT'
        else:
            status = 'WEAK'
        
        return {
            'claims': results,
            'overall_score': round(overall_score, 1),
            'total_claims': len(results),
            'status': status
        }