from fastapi import APIRouter, HTTPException

router = APIRouter(prefix="/substitution", tags=["Substitution"])

SUBSTITUTIONS = {
    'sugar': [
        {'name': 'Stevia', 'benefits': 'Zero calories, natural', 'ratio': '1:1'},
        {'name': 'Honey', 'benefits': 'Natural, minerals', 'ratio': '1:0.75'},
        {'name': 'Coconut Sugar', 'benefits': 'Lower glycemic index', 'ratio': '1:1'}
    ],
    'salt': [
        {'name': 'Sea Salt', 'benefits': 'Contains minerals', 'ratio': '1:1'},
        {'name': 'Himalayan Salt', 'benefits': 'Rich in minerals', 'ratio': '1:1'},
        {'name': 'Potassium Salt', 'benefits': 'Lower sodium', 'ratio': '1:1'}
    ],
    'oil': [
        {'name': 'Olive Oil', 'benefits': 'Heart healthy', 'ratio': '1:1'},
        {'name': 'Avocado Oil', 'benefits': 'High heat, healthy fats', 'ratio': '1:1'},
        {'name': 'Coconut Oil', 'benefits': 'MCTs, metabolism', 'ratio': '1:1'}
    ],
    'flour': [
        {'name': 'Almond Flour', 'benefits': 'Low carb, gluten-free', 'ratio': '1:1'},
        {'name': 'Coconut Flour', 'benefits': 'High fiber', 'ratio': '1:0.25'},
        {'name': 'Oat Flour', 'benefits': 'High fiber, natural', 'ratio': '1:1'}
    ]
}

@router.post("/find")
async def find_substitutions(data: dict):
    try:
        ingredient = data.get('ingredient', '').lower()
        dietary = data.get('dietary_restrictions', [])
        
        subs = SUBSTITUTIONS.get(ingredient, [])
        
        return {
            'success': True,
            'ingredient': ingredient,
            'substitutions': subs,
            'message': f'Found {len(subs)} alternatives for {ingredient}'
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/product")
async def find_product_substitutions(data: dict):
    try:
        ingredients = data.get('ingredients', [])
        results = []
        
        for ing in ingredients:
            subs = SUBSTITUTIONS.get(ing.lower(), [])
            if subs:
                results.append({
                    'ingredient': ing,
                    'alternatives': subs[:2]
                })
        
        return {
            'success': True,
            'results': results,
            'total': len(results)
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
