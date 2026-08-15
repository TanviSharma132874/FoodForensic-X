from app.models.product import ProductFingerprint, ProductVersion
from app.database import save_product, get_product_by_barcode, get_latest_version, save_product_version
from datetime import datetime
import logging

logger = logging.getLogger(__name__)

class FingerprintService:
    def __init__(self):
        self.fingerprints = {}
    
    def create_fingerprint(self, parsed_data, image_urls=None):
        """Create product fingerprint from parsed label data"""
        # Extract product name
        name = self.extract_product_name(parsed_data.get('text', ''))
        
        fingerprint = ProductFingerprint({
            'name': name,
            'barcode': parsed_data.get('barcode', ''),
            'ingredients': parsed_data.get('ingredients', []),
            'nutrition': parsed_data.get('nutrition', {}),
            'allergens': parsed_data.get('allergens', []),
            'claims': parsed_data.get('claims', []),
            'serving_size': parsed_data.get('serving_size', ''),
            'scan_date': datetime.now().isoformat(),
            'image_urls': image_urls or []
        })
        
        return fingerprint
    
    def extract_product_name(self, text):
        """Extract product name from text"""
        if not text:
            return "Unknown Product"
        
        lines = text.split('\n')
        # Try first 5 non-empty lines
        for line in lines[:5]:
            line = line.strip()
            if line and len(line) > 3 and len(line) < 60:
                # Skip lines that look like nutrition or ingredients
                skip_patterns = ['ingredient', 'nutrition', 'serving', 'amount', 
                                'contains', 'allergen', 'calorie', 'sodium', 
                                'protein', 'carb', 'fat']
                if not any(p in line.lower() for p in skip_patterns):
                    return line
        
        # Fallback: first non-empty line
        for line in lines[:10]:
            line = line.strip()
            if line and len(line) > 3:
                return line[:50]  # Limit length
        
        return "Unknown Product"
    
    def save_fingerprint(self, fingerprint):
        """Save fingerprint to database"""
        # Check if product exists by barcode
        existing = None
        if fingerprint.barcode:
            existing = get_product_by_barcode(fingerprint.barcode)
        
        product_data = fingerprint.to_dict()
        
        if existing:
            # Update existing product
            product_id = existing['_id']
            from app.database import update_product
            update_product(product_id, product_data)
            
            # Save as new version
            version = ProductVersion(product_id, product_data)
            save_product_version(product_id, version.to_dict())
            
            return product_id, True  # Updated
        else:
            # Create new product
            result = save_product(product_data)
            product_id = result.inserted_id
            
            # Save first version
            version = ProductVersion(product_id, product_data)
            save_product_version(product_id, version.to_dict())
            
            return product_id, False  # New product
    
    def compare_versions(self, product_id, new_fingerprint):
        """Compare new fingerprint with latest version"""
        latest = get_latest_version(product_id)
        
        if not latest:
            return {
                'has_changes': False,
                'changes': [],
                'is_first_version': True
            }
        
        old_fingerprint = latest['fingerprint']
        
        # Create ProductFingerprint objects for comparison
        old = ProductFingerprint(old_fingerprint)
        new = new_fingerprint
        
        changes = old.compare(new)
        
        return {
            'has_changes': len(changes) > 0,
            'changes': changes,
            'is_first_version': False,
            'previous_version': latest.get('version_number', 1)
        }