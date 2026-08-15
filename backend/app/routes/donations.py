from fastapi import APIRouter, HTTPException
from datetime import datetime
import uuid
import math
from pydantic import BaseModel
from typing import List, Optional

router = APIRouter(prefix="/donations", tags=["Donations"])

# Define request model
class FoodItem(BaseModel):
    name: str
    type: Optional[str] = "cooked"

class DonationCreate(BaseModel):
    food_items: List[FoodItem]
    quantity: float
    donor_id: Optional[str] = "hotel_001"
    donor_type: Optional[str] = "hotel"
    quality_score: Optional[float] = 85
    lat: Optional[float] = 22.3039
    lng: Optional[float] = 70.8022
    location: Optional[str] = "Rajkot"

# Mock NGO Database
NGOS = [
    {'id': 'ngo_001', 'name': 'Rajkot Children Home', 'type': 'orphanage', 'lat': 22.3039, 'lng': 70.8022, 'capacity': 50, 'current_need': 30, 'food_preferences': ['cooked', 'packaged', 'vegetarian'], 'contact': '+91 98765 43210'},
    {'id': 'ngo_002', 'name': 'Rajkot Elder Care Foundation', 'type': 'old_age_home', 'lat': 22.2966, 'lng': 70.7923, 'capacity': 40, 'current_need': 25, 'food_preferences': ['soft_food', 'vegetarian', 'healthy'], 'contact': '+91 98765 43211'},
    {'id': 'ngo_003', 'name': 'Rajkot Food Bank', 'type': 'food_bank', 'lat': 22.3094, 'lng': 70.8130, 'capacity': 100, 'current_need': 80, 'food_preferences': ['cooked', 'packaged', 'all_types'], 'contact': '+91 98765 43212'},
    {'id': 'ngo_004', 'name': 'Rajkot Shelter Trust', 'type': 'shelter', 'lat': 22.2867, 'lng': 70.7984, 'capacity': 80, 'current_need': 60, 'food_preferences': ['cooked', 'all_types'], 'contact': '+91 98765 43213'},
    {'id': 'ngo_005', 'name': 'Rajkot Hope Foundation', 'type': 'shelter', 'lat': 22.3156, 'lng': 70.8085, 'capacity': 60, 'current_need': 45, 'food_preferences': ['cooked', 'packaged', 'vegetarian'], 'contact': '+91 98765 43214'}
]

donations_db = {}

def calculate_distance(lat1, lng1, lat2, lng2):
    R = 6371
    dlat = math.radians(lat2 - lat1)
    dlng = math.radians(lng2 - lng1)
    a = math.sin(dlat/2)**2 + math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * math.sin(dlng/2)**2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1-a))
    return R * c

@router.post("/create")
async def create_donation(data: DonationCreate):
    try:
        print(f"📦 Received donation data: {data}")
        
        donation_id = str(uuid.uuid4())
        
        # Get location from request
        donor_lat = data.lat or 22.3039
        donor_lng = data.lng or 70.8022
        
        # Get food items and quantity
        food_items = data.food_items
        quantity = data.quantity
        
        print(f"📍 Location: {donor_lat}, {donor_lng}")
        print(f"🍽️ Food items: {food_items}")
        print(f"📦 Quantity: {quantity} kg")
        
        # Find matching NGOs
        matches = []
        for ngo in NGOS:
            distance = calculate_distance(donor_lat, donor_lng, ngo['lat'], ngo['lng'])
            
            if distance > 20:
                continue
            
            # Calculate match score
            score = 0
            
            # Distance score
            distance_score = max(0, 100 - (distance * 5))
            score += distance_score * 0.35
            
            # Capacity score
            available = ngo['capacity'] - ngo['current_need']
            capacity_score = min(100, (available / ngo['capacity']) * 100)
            score += capacity_score * 0.25
            
            # Food preference match
            preference_score = 50
            for item in food_items:
                item_type = item.type
                if item_type in ngo['food_preferences'] or 'all_types' in ngo['food_preferences']:
                    preference_score = 100
                    break
            score += preference_score * 0.20
            
            # Urgency score
            urgency_score = min(100, (ngo['current_need'] / ngo['capacity']) * 100)
            score += urgency_score * 0.20
            
            matches.append({
                'ngo': ngo,
                'distance': round(distance, 2),
                'match_score': round(score, 1)
            })
        
        matches.sort(key=lambda x: x['match_score'], reverse=True)
        
        donation = {
            'id': donation_id,
            'donor_id': data.donor_id,
            'food_items': [item.dict() for item in food_items],
            'quantity': quantity,
            'quality_score': data.quality_score,
            'status': 'pending',
            'created_at': datetime.now().isoformat()
        }
        
        donations_db[donation_id] = donation
        
        return {
            'success': True,
            'donation_id': donation_id,
            'donation': donation,
            'matches': matches[:5],
            'message': 'Donation created! NGOs notified.'
        }
        
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/ngos")
async def get_ngos():
    """Get all NGOs"""
    print(f"📋 Returning {len(NGOS)} NGOs")
    for ngo in NGOS:
        print(f"  - {ngo['name']}")
    return {'ngos': NGOS}