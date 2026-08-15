import math

class ChangeDetector:
    def __init__(self):
        self.significance_thresholds = {
            'HIGH': {'min_percent': 30, 'weight': 3},
            'MEDIUM': {'min_percent': 10, 'weight': 2},
            'LOW': {'min_percent': 5, 'weight': 1}
        }
    
    def detect_changes(self, old_fingerprint, new_fingerprint):
        """Detect changes between two fingerprints"""
        changes = []
        
        # Compare nutrition values
        nutrition_changes = self._compare_nutrition(
            old_fingerprint.get('nutrition', {}),
            new_fingerprint.get('nutrition', {})
        )
        changes.extend(nutrition_changes)
        
        # Compare ingredients
        ingredient_changes = self._compare_ingredients(
            old_fingerprint.get('ingredients', []),
            new_fingerprint.get('ingredients', [])
        )
        changes.extend(ingredient_changes)
        
        # Compare claims
        claim_changes = self._compare_claims(
            old_fingerprint.get('claims', []),
            new_fingerprint.get('claims', [])
        )
        changes.extend(claim_changes)
        
        # Compare allergens
        allergen_changes = self._compare_allergens(
            old_fingerprint.get('allergens', []),
            new_fingerprint.get('allergens', [])
        )
        changes.extend(allergen_changes)
        
        # Calculate overall significance
        overall_significance = self._calculate_overall_significance(changes)
        
        return {
            'changes': changes,
            'total_changes': len(changes),
            'overall_significance': overall_significance,
            'has_changes': len(changes) > 0
        }
    
    def _compare_nutrition(self, old_nutrition, new_nutrition):
        """Compare nutrition values"""
        changes = []
        all_keys = set(old_nutrition.keys()) | set(new_nutrition.keys())
        
        for key in all_keys:
            old_val = old_nutrition.get(key, 0)
            new_val = new_nutrition.get(key, 0)
            
            if old_val != new_val and old_val > 0:
                change_percent = abs((new_val - old_val) / old_val * 100)
                
                if change_percent >= 5:  # Only report 5%+ changes
                    significance = self._get_significance(change_percent)
                    
                    changes.append({
                        'type': 'nutrition',
                        'field': key,
                        'old_value': old_val,
                        'new_value': new_val,
                        'change_percent': round(change_percent, 1),
                        'significance': significance,
                        'direction': 'increase' if new_val > old_val else 'decrease'
                    })
        
        return changes
    
    def _compare_ingredients(self, old_ingredients, new_ingredients):
        """Compare ingredients lists"""
        changes = []
        old_set = set(old_ingredients)
        new_set = set(new_ingredients)
        
        if old_set == new_set:
            return changes
        
        added = new_set - old_set
        removed = old_set - new_set
        
        if added:
            changes.append({
                'type': 'ingredients',
                'field': 'added',
                'old_value': 'None',
                'new_value': ', '.join(list(added)[:5]),
                'change_percent': len(added) / max(len(old_ingredients), 1) * 100,
                'significance': 'MEDIUM',
                'direction': 'added',
                'count': len(added)
            })
        
        if removed:
            changes.append({
                'type': 'ingredients',
                'field': 'removed',
                'old_value': ', '.join(list(removed)[:5]),
                'new_value': 'None',
                'change_percent': len(removed) / max(len(old_ingredients), 1) * 100,
                'significance': 'MEDIUM',
                'direction': 'removed',
                'count': len(removed)
            })
        
        return changes
    
    def _compare_claims(self, old_claims, new_claims):
        """Compare claims"""
        changes = []
        old_set = set(old_claims)
        new_set = set(new_claims)
        
        if old_set == new_set:
            return changes
        
        added = new_set - old_set
        removed = old_set - new_set
        
        if added or removed:
            changes.append({
                'type': 'claims',
                'field': 'claims_changed',
                'old_value': ', '.join(list(old_set)[:3]),
                'new_value': ', '.join(list(new_set)[:3]),
                'change_percent': len(new_set - old_set) / max(len(old_set), 1) * 100,
                'significance': 'LOW',
                'direction': 'changed'
            })
        
        return changes
    
    def _compare_allergens(self, old_allergens, new_allergens):
        """Compare allergens"""
        changes = []
        old_set = set(old_allergens)
        new_set = set(new_allergens)
        
        if old_set == new_set:
            return changes
        
        added = new_set - old_set
        
        if added:
            changes.append({
                'type': 'allergens',
                'field': 'new_allergens',
                'old_value': ', '.join(old_set) if old_set else 'None',
                'new_value': ', '.join(added),
                'change_percent': 100,
                'significance': 'HIGH',
                'direction': 'added',
                'count': len(added)
            })
        
        return changes
    
    def _get_significance(self, change_percent):
        """Get significance level based on change percentage"""
        if change_percent >= 30:
            return 'HIGH'
        elif change_percent >= 10:
            return 'MEDIUM'
        elif change_percent >= 5:
            return 'LOW'
        else:
            return 'MINIMAL'
    
    def _calculate_overall_significance(self, changes):
        """Calculate overall change significance"""
        if not changes:
            return 'NONE'
        
        # Count changes by significance
        weights = {'HIGH': 3, 'MEDIUM': 2, 'LOW': 1}
        total_weight = 0
        
        for change in changes:
            sig = change.get('significance', 'LOW')
            total_weight += weights.get(sig, 1)
        
        # Determine overall significance
        if total_weight >= 5:
            return 'HIGH'
        elif total_weight >= 3:
            return 'MEDIUM'
        else:
            return 'LOW'
    
    def get_change_summary(self, changes_result):
        """Get human-readable change summary"""
        if not changes_result['has_changes']:
            return "No significant changes detected"
        
        summary = []
        for change in changes_result['changes']:
            if change['type'] == 'nutrition':
                direction = "increased" if change['direction'] == 'increase' else "decreased"
                summary.append(f"{change['field']} {direction} by {change['change_percent']}% ({change['old_value']} → {change['new_value']})")
            elif change['type'] == 'ingredients':
                if change['direction'] == 'added':
                    summary.append(f"New ingredients added: {change['new_value'][:50]}")
                else:
                    summary.append(f"Ingredients removed: {change['old_value'][:50]}")
            elif change['type'] == 'allergens':
                summary.append(f"New allergens detected: {change['new_value']}")
        
        return '; '.join(summary[:5])