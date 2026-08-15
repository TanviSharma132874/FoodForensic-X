from fastapi import APIRouter, HTTPException
from datetime import datetime
import random

router = APIRouter(prefix="/prices", tags=["Prices"])

STORES = ['Amazon', 'BigBasket', 'Local Store', 'Flipkart', 'Grofers']
price_db = {}

def generate_prices():
    base = random.randint(20, 500)
    prices = {}
    for store in STORES:
        prices[store] = round(base * (1 + random.uniform(-0.2, 0.3)), 2)
    return prices

@router.post("/track")
async def track_price(data: dict):
    try:
        product_id = data.get('product_id', str(random.randint(1000, 9999)))
        product_name = data.get('product_name', 'Unknown Product')
        
        if product_id not in price_db:
            price_db[product_id] = {'prices': []}
        
        current = generate_prices()
        best_store = min(current, key=current.get)
        best_price = current[best_store]
        
        price_db[product_id]['prices'].append({
            'timestamp': datetime.now().isoformat(),
            'prices': current,
            'best': {'store': best_store, 'price': best_price}
        })
        
        if len(price_db[product_id]['prices']) > 30:
            price_db[product_id]['prices'] = price_db[product_id]['prices'][-30:]
        
        avg = sum(current.values()) / len(current)
        
        return {
            'success': True,
            'product_id': product_id,
            'product_name': product_name,
            'prices': current,
            'best_price': best_price,
            'best_store': best_store,
            'savings': round(avg - best_price, 2),
            'history': price_db[product_id]['prices'][-5:]
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/best-deals")
async def get_best_deals():
    deals = []
    for pid, data in price_db.items():
        if data['prices']:
            latest = data['prices'][-1]
            avg = sum(latest['prices'].values()) / len(latest['prices'])
            savings = round(avg - latest['best']['price'], 2)
            if savings > 5:
                deals.append({
                    'product_id': pid,
                    'savings': savings,
                    'best_price': latest['best']['price'],
                    'best_store': latest['best']['store']
                })
    
    deals.sort(key=lambda x: x['savings'], reverse=True)
    return {'deals': deals[:10]}