from fastapi import APIRouter, HTTPException

router = APIRouter(prefix="/sustainability", tags=["Sustainability"])

CARBON_DATA = {
    'chips': {'co2': 2.5, 'water': 150, 'rating': 'C'},
    'milk': {'co2': 1.8, 'water': 200, 'rating': 'B'},
    'meat': {'co2': 5.0, 'water': 500, 'rating': 'E'},
    'veg': {'co2': 1.0, 'water': 100, 'rating': 'A'},
    'fruit': {'co2': 0.8, 'water': 80, 'rating': 'A'},
    'bread': {'co2': 1.2, 'water': 120, 'rating': 'B'},
    'default': {'co2': 2.0, 'water': 200, 'rating': 'C'}
}

ECO_ALTERNATIVES = {
    'chips': 'Local homemade chips',
    'meat': 'Plant-based protein',
    'milk': 'Oat milk',
    'rice': 'Quinoa'
}

@router.post("/calculate")
async def calculate_carbon(data: dict):
    try:
        product_type = data.get('product_type', 'default').lower()
        quantity = data.get('quantity', 1)
        product_name = data.get('product_name', 'Unknown')
        
        info = CARBON_DATA.get(product_type, CARBON_DATA['default'])
        
        total_co2 = info['co2'] * quantity
        total_water = info['water'] * quantity
        
        rating_text = {
            'A': 'Excellent - Very sustainable',
            'B': 'Good - Sustainable',
            'C': 'Average - Needs improvement',
            'D': 'Below Average - Consider alternatives',
            'E': 'Poor - Highly unsustainable'
        }
        
        annual_co2 = total_co2 * 12
        trees = round(annual_co2 / 20, 1)
        
        alternative = ECO_ALTERNATIVES.get(product_type, 'Local seasonal produce')
        
        return {
            'success': True,
            'product_name': product_name,
            'carbon_footprint': {
                'co2_kg': round(total_co2, 2),
                'water_litres': round(total_water, 2),
                'rating': info['rating'],
                'rating_description': rating_text.get(info['rating'], '')
            },
            'eco_alternative': alternative,
            'annual_impact': {
                'co2_kg': round(annual_co2, 2),
                'trees_needed': trees
            },
            'recommendation': f'Switch to {alternative} to reduce carbon footprint'
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))