from app.config import Config

class IntegrityScorer:
    def __init__(self):
        self.weights = Config.FCE_WEIGHTS
    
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
    
    def _safe_round(self, value):
        try:
            return round(float(value), 1)
        except (ValueError, TypeError):
            return 0.0
    
    def calculate_score(self, claim_analysis, change_analysis, nutrition_data, ingredients):
        """Calculate overall Food Integrity Score"""
        
        # 1. Claim Evidence Score
        claim_score = self._safe_float(claim_analysis.get('overall_score', 50))
        
        # 2. Nutrition Alignment Score
        nutrition_score = self._calculate_nutrition_score(nutrition_data)
        
        # 3. Ingredient Alignment Score
        ingredient_score = self._calculate_ingredient_score(ingredients)
        
        # 4. Historical Consistency Score
        historical_score = self._calculate_historical_score(change_analysis)
        
        # 5. Contradiction Penalty
        contradiction_penalty = self._calculate_contradiction_penalty(claim_analysis, nutrition_data)
        
        # Calculate weighted score
        weighted_score = (
            self.weights['evidence_strength'] * claim_score +
            self.weights['nutrition_alignment'] * nutrition_score +
            self.weights['ingredient_alignment'] * ingredient_score +
            self.weights['historical_consistency'] * historical_score -
            self.weights['contradiction_penalty'] * contradiction_penalty
        )
        
        # Normalize to 0-100
        final_score = max(0.0, min(100.0, weighted_score))
        
        return {
            'overall_score': self._safe_round(final_score),
            'components': {
                'claim_evidence': self._safe_round(claim_score),
                'nutrition_alignment': self._safe_round(nutrition_score),
                'ingredient_alignment': self._safe_round(ingredient_score),
                'historical_consistency': self._safe_round(historical_score),
                'contradiction_penalty': self._safe_round(contradiction_penalty)
            },
            'status': self._get_status(final_score)
        }
    
    def _calculate_nutrition_score(self, nutrition_data):
        """Calculate nutrition alignment score - CORRECTED"""
        if not nutrition_data:
            return 50.0
        
        score = 100.0
        penalties = 0
        
        # Get values safely
        calories = self._safe_float(nutrition_data.get('calories', 0))
        protein = self._safe_float(nutrition_data.get('protein', 0))
        fat = self._safe_float(nutrition_data.get('fat', 0))
        saturated_fat = self._safe_float(nutrition_data.get('saturated_fat', 0))
        sugar = self._safe_float(nutrition_data.get('sugar', 0))
        sodium = self._safe_float(nutrition_data.get('sodium', 0))
        fiber = self._safe_float(nutrition_data.get('fiber', 0))
        
        # ============================================
        # STRICT PENALTY SYSTEM
        # ============================================
        
        # 1. Calories Penalty
        if calories > 400:
            penalties += 30
        elif calories > 300:
            penalties += 20
        elif calories > 200:
            penalties += 10
        
        # 2. Fat Penalty
        if fat > 20:
            penalties += 25
        elif fat > 15:
            penalties += 15
        elif fat > 10:
            penalties += 8
        
        # 3. Saturated Fat Penalty
        if saturated_fat > 10:
            penalties += 20
        elif saturated_fat > 7:
            penalties += 12
        elif saturated_fat > 5:
            penalties += 6
        
        # 4. Sugar Penalty
        if sugar > 20:
            penalties += 30
        elif sugar > 15:
            penalties += 20
        elif sugar > 10:
            penalties += 12
        elif sugar > 5:
            penalties += 6
        
        # 5. Sodium Penalty
        if sodium > 400:
            penalties += 20
        elif sodium > 300:
            penalties += 12
        elif sodium > 200:
            penalties += 6
        
        # 6. Fiber Bonus
        if fiber >= 7:
            penalties -= 15
        elif fiber >= 5:
            penalties -= 10
        elif fiber >= 3:
            penalties -= 5
        
        # 7. Protein Bonus
        if protein >= 20:
            penalties -= 10
        elif protein >= 15:
            penalties -= 5
        elif protein >= 10:
            penalties -= 3
        
        # 8. Processed Food Penalty
        if sugar > 10 and fiber < 3:
            penalties += 10
        
        # 9. Natural Food Bonus (clean ingredients)
        if sugar < 5 and fat < 10 and sodium < 200:
            penalties -= 10
        
        # Calculate final score
        final_score = max(0, min(100, score - penalties))
        
        return self._safe_round(final_score)
    
    def _calculate_ingredient_score(self, ingredients):
        """Calculate ingredient transparency score"""
        if not ingredients:
            return 50.0
        
        score = 100.0
        additive_count = 0
        
        additive_patterns = ['e', 'ins', 'additive', 'preservative', 'emulsifier', 
                            'color', 'flavor', 'sweetener', 'stabilizer', 'thickener']
        
        for ingredient in ingredients:
            if not isinstance(ingredient, str):
                continue
            ing_lower = ingredient.lower()
            if any(pattern in ing_lower for pattern in additive_patterns):
                additive_count += 1
        
        if additive_count > 3:
            score -= 20
        elif additive_count > 1:
            score -= 10
        
        if len(ingredients) > 10:
            score -= 10
        elif len(ingredients) > 7:
            score -= 5
        
        if len(ingredients) <= 5 and additive_count == 0:
            score += 10
        
        return max(0.0, min(100.0, score))
    
    def _calculate_historical_score(self, change_analysis):
        if not change_analysis:
            return 80.0
        
        changes = change_analysis.get('changes', [])
        if not changes:
            return 100.0
        
        high_changes = 0
        for c in changes:
            if c.get('significance') == 'HIGH':
                high_changes += 1
        
        consistency = max(0, 100 - (high_changes * 15) - (len(changes) * 5))
        return min(100.0, float(consistency))
    
    def _calculate_contradiction_penalty(self, claim_analysis, nutrition_data):
        if not claim_analysis or not claim_analysis.get('claims'):
            return 0.0
        
        penalty = 0.0
        claims = claim_analysis['claims']
        
        for claim in claims:
            if isinstance(claim, dict):
                status = claim.get('status', '')
                if status == 'WEAK':
                    penalty += 5
                elif status == 'NEEDS_CONTEXT':
                    penalty += 2
        
        return min(20.0, penalty)
    
    def _get_status(self, score):
        score_val = self._safe_float(score)
        if score_val >= 80:
            return 'EXCELLENT'
        elif score_val >= 65:
            return 'GOOD'
        elif score_val >= 50:
            return 'FAIR'
        elif score_val >= 35:
            return 'POOR'
        else:
            return 'CONCERNING'
    
    def get_risk_signals(self, nutrition_data, allergens):
        risks = []
        thresholds = Config.RISK_THRESHOLDS
        
        sodium = self._safe_float(nutrition_data.get('sodium', 0))
        sugar = self._safe_float(nutrition_data.get('sugar', 0))
        fat = self._safe_float(nutrition_data.get('fat', 0))
        protein = self._safe_float(nutrition_data.get('protein', 0))
        fiber = self._safe_float(nutrition_data.get('fiber', 0))
        calories = self._safe_float(nutrition_data.get('calories', 0))
        
        if sodium > thresholds.get('sodium_high', 400):
            risks.append(f"High sodium: {sodium:.0f}mg per serving")
        
        if sugar > thresholds.get('sugar_high', 15):
            risks.append(f"High sugar: {sugar:.0f}g per serving")
        
        if fat > thresholds.get('fat_high', 15):
            risks.append(f"High fat: {fat:.0f}g per serving")
        
        if protein < thresholds.get('protein_low', 5) and protein > 0:
            risks.append(f"Low protein: {protein:.0f}g per serving")
        
        if fiber < thresholds.get('fiber_low', 3) and fiber > 0:
            risks.append(f"Low fiber: {fiber:.0f}g per serving")
        
        if calories > 400:
            risks.append(f"High calories: {calories:.0f} per serving")
        
        if allergens and len(allergens) > 0:
            risks.append(f"Contains allergens: {', '.join(allergens)}")
        
        return risks