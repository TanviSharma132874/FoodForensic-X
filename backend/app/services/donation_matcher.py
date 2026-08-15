import math

class DonationMatcher:
    def __init__(self):
        # ============================================
        # ONLY RAJKOT NGOS - NO DELHI NGOS!
        # ============================================
        self.ngos = [
            {
                'id': 'ngo_rjt_001',
                'name': 'Rajkot Children Home',
                'type': 'orphanage',
                'lat': 22.3039,
                'lng': 70.8022,
                'address': 'Near Race Course, Rajkot - 360001',
                'city': 'Rajkot',
                'capacity': 50,
                'current_need': 30,
                'food_preferences': ['cooked', 'packaged', 'vegetarian'],
                'contact': '+91 98765 43210',
                'email': 'info@rajkotchildren.org'
            },
            {
                'id': 'ngo_rjt_002',
                'name': 'Rajkot Elder Care Foundation',
                'type': 'old_age_home',
                'lat': 22.2966,
                'lng': 70.7923,
                'address': 'Kalavad Road, Rajkot - 360005',
                'city': 'Rajkot',
                'capacity': 40,
                'current_need': 25,
                'food_preferences': ['soft_food', 'vegetarian', 'healthy'],
                'contact': '+91 98765 43211',
                'email': 'info@rajkoteldercare.org'
            },
            {
                'id': 'ngo_rjt_003',
                'name': 'Rajkot Food Bank',
                'type': 'food_bank',
                'lat': 22.3094,
                'lng': 70.8130,
                'address': 'Jail Road, Rajkot - 360001',
                'city': 'Rajkot',
                'capacity': 100,
                'current_need': 80,
                'food_preferences': ['cooked', 'packaged', 'all_types'],
                'contact': '+91 98765 43212',
                'email': 'info@rajkotfoodbank.org'
            },
            {
                'id': 'ngo_rjt_004',
                'name': 'Rajkot Shelter Trust',
                'type': 'shelter',
                'lat': 22.2867,
                'lng': 70.7984,
                'address': 'Amrapali Complex, Rajkot - 360002',
                'city': 'Rajkot',
                'capacity': 80,
                'current_need': 60,
                'food_preferences': ['cooked', 'all_types'],
                'contact': '+91 98765 43213',
                'email': 'info@rajkotshelter.org'
            },
            {
                'id': 'ngo_rjt_005',
                'name': 'Rajkot Hope Foundation',
                'type': 'shelter',
                'lat': 22.3156,
                'lng': 70.8085,
                'address': 'University Road, Rajkot - 360005',
                'city': 'Rajkot',
                'capacity': 60,
                'current_need': 45,
                'food_preferences': ['cooked', 'packaged', 'vegetarian'],
                'contact': '+91 98765 43214',
                'email': 'info@rajkothope.org'
            }
        ]
    
    def calculate_distance(self, lat1, lng1, lat2, lng2):
        """Calculate distance between two points using Haversine formula"""
        R = 6371  # Earth's radius in km
        dlat = math.radians(lat2 - lat1)
        dlng = math.radians(lng2 - lng1)
        a = math.sin(dlat/2)**2 + math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * math.sin(dlng/2)**2
        c = 2 * math.atan2(math.sqrt(a), math.sqrt(1-a))
        return R * c
    
    def find_matches(self, donor_lat, donor_lng, food_items, quantity):
        """Find matching NGOs for donation"""
        matches = []
        
        print(f"📍 Donor location: {donor_lat}, {donor_lng}")
        print(f"📦 Checking {len(self.ngos)} Rajkot NGOs...")
        
        for ngo in self.ngos:
            distance = self.calculate_distance(
                donor_lat, donor_lng,
                ngo['lat'], ngo['lng']
            )
            
            print(f"  {ngo['name']}: {distance:.2f} km")
            
            # Only include NGOs within 20km
            if distance > 20:
                print(f"    ❌ Skipped (>{20}km)")
                continue
            
            # Calculate match score
            score = 0
            
            # Distance score (closer = higher)
            distance_score = max(0, 100 - (distance * 5))
            score += distance_score * 0.35
            
            # Capacity score (more need = higher)
            available = ngo['capacity'] - ngo['current_need']
            capacity_score = min(100, (available / ngo['capacity']) * 100)
            score += capacity_score * 0.25
            
            # Food preference match
            preference_score = 50
            for item in food_items:
                item_type = item.get('type', 'cooked')
                if item_type in ngo['food_preferences'] or 'all_types' in ngo['food_preferences']:
                    preference_score = 100
                    break
            score += preference_score * 0.20
            
            # Urgency score (more need = higher)
            urgency_score = min(100, (ngo['current_need'] / ngo['capacity']) * 100)
            score += urgency_score * 0.20
            
            matches.append({
                'ngo': ngo,
                'distance': round(distance, 2),
                'match_score': round(score, 1)
            })
        
        # Sort by match score (highest first)
        matches.sort(key=lambda x: x['match_score'], reverse=True)
        print(f"✅ Found {len(matches)} matches")
        return matches[:5]

    def track_impact(self, donation):
        """Calculate impact of donation"""
        quantity = donation.get('quantity', 0)
        meals = quantity * 2  # Assuming 2 meals per kg
        co2_saved = meals * 0.5  # 0.5kg CO2 saved per meal
        
        return {
            'meals_served': int(meals),
            'co2_saved': round(co2_saved, 2),
            'people_helped': int(meals / 3),  # 3 meals per person per day
            'food_waste_prevented': round(quantity, 2)
        }