import uuid
from datetime import datetime
import json
import os

# In-memory storage
products_db = {}
scans_db = {}
versions_db = {}

# These are needed for the routes
products_collection = products_db
scans_collection = scans_db
versions_collection = versions_db

def get_product_by_id(product_id):
    """Get product by ID - FIXED"""
    print(f"🔍 Looking for product ID: {product_id}")
    print(f"📦 Available IDs: {list(products_db.keys())}")
    
    # Direct lookup in dictionary
    if product_id in products_db:
        print(f"✅ Found directly: {product_id}")
        return products_db[product_id]
    
    # Check by _id or id field
    for key, product in products_db.items():
        if product.get('_id') == product_id or product.get('id') == product_id:
            print(f"✅ Found by field: {product_id}")
            return product
    
    print(f"❌ Product not found: {product_id}")
    return None

def get_product_by_barcode(barcode):
    for product in products_db.values():
        if product.get('barcode') == barcode:
            return product
    return None

def save_product(product_data):
    if '_id' not in product_data:
        product_data['_id'] = str(uuid.uuid4())
    if 'id' not in product_data:
        product_data['id'] = product_data['_id']
    product_data['created_at'] = datetime.now().isoformat()
    
    # Save to database
    products_db[product_data['_id']] = product_data
    
    print(f"✅ Product saved: {product_data.get('name', 'Unknown')} ({product_data['_id']})")
    print(f"📦 Total products: {len(products_db)}")
    print(f"📦 Available IDs: {list(products_db.keys())}")
    
    return type('obj', (object,), {'inserted_id': product_data['_id']})()

def update_product(product_id, product_data):
    product_data['updated_at'] = datetime.now().isoformat()
    
    if product_id in products_db:
        products_db[product_id].update(product_data)
        return True
    
    for key, product in products_db.items():
        if product.get('id') == product_id or product.get('_id') == product_id:
            products_db[key].update(product_data)
            return True
    
    return False

def save_scan(scan_data):
    scan_data['_id'] = str(uuid.uuid4())
    scan_data['created_at'] = datetime.now().isoformat()
    scans_db[scan_data['_id']] = scan_data
    return scan_data

def save_product_version(product_id, version_data):
    version_data['_id'] = str(uuid.uuid4())
    version_data['product_id'] = product_id
    version_data['created_at'] = datetime.now().isoformat()
    
    if product_id not in versions_db:
        versions_db[product_id] = []
    versions_db[product_id].append(version_data)
    return version_data

def get_product_versions(product_id):
    return versions_db.get(product_id, [])

def get_latest_version(product_id):
    versions = versions_db.get(product_id, [])
    return versions[-1] if versions else None

def delete_product(product_id):
    product_to_delete = None
    for key, product in products_db.items():
        if key == product_id or product.get('id') == product_id or product.get('_id') == product_id:
            product_to_delete = key
            break
    
    if product_to_delete:
        del products_db[product_to_delete]
    
    if product_id in versions_db:
        del versions_db[product_id]
    
    for key in list(scans_db.keys()):
        if scans_db[key].get('product_id') == product_id:
            del scans_db[key]
    
    return True

# Load sample data
def load_sample_data():
    try:
        possible_paths = [
            os.path.join(os.path.dirname(__file__), '..', '..', 'data', 'sample_products.json'),
            os.path.join(os.path.dirname(__file__), '..', 'data', 'sample_products.json'),
            os.path.join(os.path.dirname(__file__), 'data', 'sample_products.json'),
            'data/sample_products.json'
        ]
        
        sample_path = None
        for path in possible_paths:
            if os.path.exists(path):
                sample_path = path
                break
        
        if sample_path:
            print(f"📂 Loading sample data from: {sample_path}")
            with open(sample_path, 'r') as f:
                data = json.load(f)
                loaded_count = 0
                for product in data.get('products', []):
                    if '_id' not in product:
                        product['_id'] = product.get('id', str(uuid.uuid4()))
                    if 'id' not in product:
                        product['id'] = product['_id']
                    
                    if 'integrity_score' not in product:
                        product['integrity_score'] = {
                            'overall_score': 70,
                            'status': 'GOOD'
                        }
                    
                    products_db[product['_id']] = product
                    loaded_count += 1
                
                print(f"✅ Loaded {loaded_count} sample products")
        else:
            print("⚠️ Sample data file not found.")
            
    except Exception as e:
        print(f"⚠️ Error loading sample data: {e}")

# Load sample data
load_sample_data()

print(f"📦 Total products in DB: {len(products_db)}")
print(f"   Product IDs: {list(products_db.keys())}")

print("✅ Using in-memory database (no MongoDB needed!)")