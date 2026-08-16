from fastapi import APIRouter, HTTPException, Query
from typing import Optional
import uuid

from app.database import get_product_by_id, get_product_versions, get_latest_version, products_db

router = APIRouter(prefix="/products", tags=["Products"])

# ============================================================
# IMPORTANT: SEARCH ROUTE MUST COME BEFORE {product_id}
# ============================================================

@router.get("/search")
async def search_products(
    q: Optional[str] = Query(None, description="Search query for product name"),
    barcode: Optional[str] = Query(None, description="Product barcode")
):
    """Search products by name or barcode"""
    print(f"🔍 Searching: q={q}, barcode={barcode}")
    print(f"📦 Products in DB: {len(products_db)}")
    print(f"📦 Available IDs: {list(products_db.keys())}")
    
    results = []
    
    if not q and not barcode:
        for product_id, product in products_db.items():
            results.append({
                'id': product.get('_id') or product.get('id') or product_id,
                'name': product.get('name', 'Unknown Product'),
                'brand': product.get('brand', 'Unknown Brand'),
                'barcode': product.get('barcode'),
                'integrity_score': product.get('integrity_score', {}).get('overall_score', 0),
                'ingredients': product.get('ingredients', []),
                'allergens': product.get('allergens', []),
                'claims': product.get('claims', []),
                'scan_date': product.get('scan_date')
            })
    else:
        search_term = q.lower() if q else ''
        for product_id, product in products_db.items():
            name = product.get('name', '').lower()
            product_barcode = product.get('barcode', '')
            
            match = False
            if search_term and search_term in name:
                match = True
            elif barcode and barcode == product_barcode:
                match = True
            
            if match:
                results.append({
                    'id': product.get('_id') or product.get('id') or product_id,
                    'name': product.get('name', 'Unknown Product'),
                    'brand': product.get('brand', 'Unknown Brand'),
                    'barcode': product.get('barcode'),
                    'integrity_score': product.get('integrity_score', {}).get('overall_score', 0),
                    'ingredients': product.get('ingredients', []),
                    'allergens': product.get('allergens', []),
                    'claims': product.get('claims', []),
                    'scan_date': product.get('scan_date')
                })
    
    results.sort(key=lambda x: x['name'])
    
    print(f"✅ Found {len(results)} results")
    
    return {
        'total': len(results),
        'products': results[:20]
    }


@router.get("/{product_id}")
async def get_product(product_id: str):
    """Get product details by ID"""
    print(f"🔍 GET /products/{product_id}")
    print(f"📦 Available IDs: {list(products_db.keys())}")
    
    # Try direct lookup
    product = products_db.get(product_id)
    
    # If not found, search by id field
    if not product:
        for key, p in products_db.items():
            if p.get('id') == product_id or p.get('_id') == product_id:
                product = p
                break
    
    if not product:
        print(f"❌ Product not found: {product_id}")
        raise HTTPException(status_code=404, detail="Product not found")
    
    print(f"✅ Product found: {product.get('name')}")
    
    return {
        'id': product.get('_id') or product.get('id'),
        'name': product.get('name', 'Unknown Product'),
        'barcode': product.get('barcode'),
        'ingredients': product.get('ingredients', []),
        'nutrition': product.get('nutrition', {}),
        'allergens': product.get('allergens', []),
        'claims': product.get('claims', []),
        'serving_size': product.get('serving_size', ''),
        'integrity_score': product.get('integrity_score', {}),
        'risk_signals': product.get('risk_signals', []),
        'scan_date': product.get('scan_date'),
        'fingerprint_hash': product.get('fingerprint_hash')
    }


@router.get("/{product_id}/versions")
async def get_versions(product_id: str):
    product = get_product_by_id(product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    
    versions = get_product_versions(product_id)
    
    return {
        'product_id': product_id,
        'product_name': product.get('name', 'Unknown Product'),
        'total_versions': len(versions),
        'versions': [
            {
                'version_number': v.get('version_number', i + 1),
                'timestamp': v.get('created_at'),
                'fingerprint_hash': v.get('fingerprint', {}).get('fingerprint_hash'),
                'ingredients_count': len(v.get('fingerprint', {}).get('ingredients', [])),
                'claims': v.get('fingerprint', {}).get('claims', [])
            }
            for i, v in enumerate(versions)
        ]
    }


@router.get("/{product_id}/latest")
async def get_latest(product_id: str):
    product = get_product_by_id(product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    
    latest = get_latest_version(product_id)
    
    if not latest:
        raise HTTPException(status_code=404, detail="No versions found")
    
    return {
        'product_id': product_id,
        'product_name': product.get('name', 'Unknown Product'),
        'version': latest.get('version_number', 1),
        'fingerprint': latest.get('fingerprint', {}),
        'timestamp': latest.get('created_at')
    }