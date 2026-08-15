from datetime import datetime
from typing import List, Dict, Optional
import hashlib
import json

class ProductFingerprint:
    def __init__(self, data: Dict):
        self.name = data.get('name', 'Unknown Product')
        self.barcode = data.get('barcode', '')
        self.ingredients = data.get('ingredients', [])
        self.nutrition = data.get('nutrition', {})
        self.allergens = data.get('allergens', [])
        self.claims = data.get('claims', [])
        self.serving_size = data.get('serving_size', '')
        self.scan_date = data.get('scan_date', datetime.now().isoformat())
        self.image_urls = data.get('image_urls', [])
    
    def _safe_float(self, value):
        """Safely convert any value to float"""
        if value is None:
            return 0.0
        if isinstance(value, (int, float)):
            return float(value)
        if isinstance(value, str):
            # Remove any non-numeric characters except decimal point and minus sign
            cleaned = ''.join(c for c in value if c.isdigit() or c == '.' or c == '-')
            if cleaned and cleaned not in ['-', '.']:
                try:
                    return float(cleaned)
                except ValueError:
                    return 0.0
        return 0.0
    
    def _safe_round(self, value, decimals=2):
        """Safely round a value"""
        try:
            float_val = self._safe_float(value)
            return round(float_val, decimals)
        except (ValueError, TypeError):
            return 0.0
    
    def to_dict(self):
        return {
            'name': self.name,
            'barcode': self.barcode,
            'ingredients': self.ingredients,
            'nutrition': self.nutrition,
            'allergens': self.allergens,
            'claims': self.claims,
            'serving_size': self.serving_size,
            'scan_date': self.scan_date,
            'image_urls': self.image_urls,
            'fingerprint_hash': self.generate_hash()
        }
    
    def generate_hash(self):
        """Generate unique product fingerprint hash"""
        # Safely round nutrition values
        rounded_nutrition = {}
        for k, v in self.nutrition.items():
            rounded_nutrition[k] = self._safe_round(v, 2)
        
        data = {
            'ingredients': sorted(self.ingredients),
            'nutrition': rounded_nutrition,
            'allergens': sorted(self.allergens),
            'claims': sorted(self.claims)
        }
        json_str = json.dumps(data, sort_keys=True)
        return hashlib.md5(json_str.encode()).hexdigest()
    
    def compare(self, other):
        """Compare two fingerprints"""
        changes = []
        
        # Compare nutrition
        all_nutrition_keys = set(self.nutrition.keys()) | set(other.nutrition.keys())
        for key in all_nutrition_keys:
            val1 = self._safe_float(self.nutrition.get(key, 0))
            val2 = self._safe_float(other.nutrition.get(key, 0))
            
            if val1 != val2 and val1 > 0:
                change_percent = abs((val2 - val1) / val1 * 100)
                if change_percent > 5:  # Only report changes > 5%
                    changes.append({
                        'field': f'nutrition.{key}',
                        'old_value': val1,
                        'new_value': val2,
                        'change_percent': round(change_percent, 1),
                        'significance': 'HIGH' if change_percent > 25 else 'MEDIUM' if change_percent > 10 else 'LOW'
                    })
        
        # Compare ingredients
        if set(self.ingredients) != set(other.ingredients):
            added = [i for i in other.ingredients if i not in self.ingredients]
            removed = [i for i in self.ingredients if i not in other.ingredients]
            
            if added:
                changes.append({
                    'field': 'ingredients.added',
                    'old_value': 'None',
                    'new_value': ', '.join(added[:5]),
                    'significance': 'MEDIUM'
                })
            if removed:
                changes.append({
                    'field': 'ingredients.removed',
                    'old_value': ', '.join(removed[:5]),
                    'new_value': 'None',
                    'significance': 'MEDIUM'
                })
        
        # Compare claims
        if set(self.claims) != set(other.claims):
            changes.append({
                'field': 'claims',
                'old_value': ', '.join(self.claims[:3]),
                'new_value': ', '.join(other.claims[:3]),
                'significance': 'LOW'
            })
        
        # Compare allergens
        if set(self.allergens) != set(other.allergens):
            changes.append({
                'field': 'allergens',
                'old_value': ', '.join(self.allergens) if self.allergens else 'None',
                'new_value': ', '.join(other.allergens) if other.allergens else 'None',
                'significance': 'HIGH'
            })
        
        return changes

class ProductVersion:
    def __init__(self, product_id: str, fingerprint: Dict, scan_id: str = None):
        self.product_id = product_id
        self.fingerprint = fingerprint
        self.scan_id = scan_id
        self.timestamp = datetime.now().isoformat()
        self.version_number = 1
    
    def to_dict(self):
        return {
            'product_id': self.product_id,
            'scan_id': self.scan_id,
            'fingerprint': self.fingerprint,
            'timestamp': self.timestamp,
            'version_number': self.version_number
        }