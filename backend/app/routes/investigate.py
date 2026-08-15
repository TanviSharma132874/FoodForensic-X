from fastapi import APIRouter, HTTPException
from datetime import datetime
import logging

from app.database import get_product_by_id, get_product_versions
from app.services.claim_engine import ClaimEngine
from app.services.integrity_scorer import IntegrityScorer
from app.services.change_detector import ChangeDetector
from app.services.fingerprint import FingerprintService
from app.services.ollama_analyzer import OllamaAnalyzer

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/investigate", tags=["Investigation"])

claim_engine = ClaimEngine()
integrity_scorer = IntegrityScorer()
change_detector = ChangeDetector()
fingerprint_service = FingerprintService()
ollama_analyzer = OllamaAnalyzer(model="llama3.2:1b")

@router.get("/{product_id}")
async def investigate_product(product_id: str):
    """Full investigation report for a product"""
    product = get_product_by_id(product_id)
    
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    
    # Get versions
    versions = get_product_versions(product_id)
    
    # Analyze current product
    nutrition = product.get('nutrition', {})
    ingredients = product.get('ingredients', [])
    claims = product.get('claims', [])
    
    claim_analysis = claim_engine.analyze_claims(claims, nutrition)
    
    # Calculate integrity score using the scorer
    integrity_score = integrity_scorer.calculate_score(
        claim_analysis,
        {},
        nutrition,
        ingredients
    )
    
    # Get risk signals
    risk_signals = integrity_scorer.get_risk_signals(
        nutrition,
        product.get('allergens', [])
    )
    
    # Build timeline
    timeline = []
    if len(versions) > 1:
        for v in versions[:5]:
            fp = v.get('fingerprint', {})
            timeline.append({
                'version': v.get('version_number', 1),
                'date': v.get('created_at'),
                'ingredients_count': len(fp.get('ingredients', [])),
                'claims': fp.get('claims', []),
                'nutrition': fp.get('nutrition', {})
            })
    else:
        timeline.append({
            'version': 1,
            'date': product.get('scan_date'),
            'ingredients_count': len(ingredients),
            'claims': claims,
            'nutrition': nutrition
        })
    
    # Generate report
    report = {
        'product_id': product_id,
        'name': product.get('name', 'Unknown Product'),
        'scan_date': product.get('scan_date', datetime.now().isoformat()),
        'integrity_score': integrity_score,
        'claim_analysis': claim_analysis,
        'change_analysis': {},
        'risk_signals': risk_signals,
        'nutrition': nutrition,
        'ingredients': ingredients,
        'allergens': product.get('allergens', []),
        'total_versions': len(versions),
        'timeline': timeline,
        'timestamp': datetime.now().isoformat()
    }
    
    # Add AI summary
    if ollama_analyzer.available:
        try:
            summary = ollama_analyzer.product_summary(report)
            if summary:
                report['ai_summary'] = summary
        except Exception as e:
            logger.warning(f"Ollama summary failed: {e}")
    
    return report

@router.get("/compare/{product_id1}/{product_id2}")
async def compare_products(product_id1: str, product_id2: str):
    """Compare two products with CORRECT scoring"""
    product1 = get_product_by_id(product_id1)
    product2 = get_product_by_id(product_id2)
    
    if not product1:
        raise HTTPException(status_code=404, detail=f"Product {product_id1} not found")
    if not product2:
        raise HTTPException(status_code=404, detail=f"Product {product_id2} not found")
    
    # Analyze both products using the INTEGRITY SCORER
    nutrition1 = product1.get('nutrition', {})
    nutrition2 = product2.get('nutrition', {})
    ingredients1 = product1.get('ingredients', [])
    ingredients2 = product2.get('ingredients', [])
    claims1 = product1.get('claims', [])
    claims2 = product2.get('claims', [])
    
    # Get claim analysis
    claim_analysis1 = claim_engine.analyze_claims(claims1, nutrition1)
    claim_analysis2 = claim_engine.analyze_claims(claims2, nutrition2)
    
    # Calculate INTEGRITY SCORES using the scorer
    score1 = integrity_scorer.calculate_score(
        claim_analysis1,
        {},
        nutrition1,
        ingredients1
    )
    score2 = integrity_scorer.calculate_score(
        claim_analysis2,
        {},
        nutrition2,
        ingredients2
    )
    
    # Extract overall scores
    score1_value = score1.get('overall_score', 50)
    score2_value = score2.get('overall_score', 50)
    
    # Build metrics
    metrics = []
    
    # Claim score
    metrics.append({
        'label': 'Claim Evidence Score',
        'a': round(claim_analysis1.get('overall_score', 50), 1),
        'b': round(claim_analysis2.get('overall_score', 50), 1)
    })
    
    # Ingredient count
    metrics.append({
        'label': 'Ingredients Count',
        'a': len(ingredients1),
        'b': len(ingredients2)
    })
    
    # Allergen count
    metrics.append({
        'label': 'Allergens Count',
        'a': len(product1.get('allergens', [])),
        'b': len(product2.get('allergens', []))
    })
    
    # Claim count
    metrics.append({
        'label': 'Claims Count',
        'a': len(claims1),
        'b': len(claims2)
    })
    
    # Nutrition comparison
    nutrition_keys = ['calories', 'protein', 'fat', 'sugar', 'sodium', 'fiber']
    for key in nutrition_keys:
        val1 = nutrition1.get(key, 0)
        val2 = nutrition2.get(key, 0)
        if val1 > 0 or val2 > 0:
            metrics.append({
                'label': key.title(),
                'a': val1,
                'b': val2
            })
    
    # Determine winner based on INTEGRITY SCORES
    if score1_value > score2_value:
        winner = 'product_a'
    elif score2_value > score1_value:
        winner = 'product_b'
    else:
        winner = 'tie'
    
    return {
        'product_a': {
            'id': product_id1,
            'name': product1.get('name', 'Product A'),
            'score': round(score1_value, 1)
        },
        'product_b': {
            'id': product_id2,
            'name': product2.get('name', 'Product B'),
            'score': round(score2_value, 1)
        },
        'metrics': metrics,
        'winner': winner
    }

@router.get("/product/{product_id}/timeline")
async def get_timeline(product_id: str):
    """Get product change timeline"""
    product = get_product_by_id(product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    
    versions = get_product_versions(product_id)
    
    if not versions:
        raise HTTPException(status_code=404, detail="No versions found")
    
    timeline = []
    for i, version in enumerate(versions):
        fingerprint = version.get('fingerprint', {})
        timeline.append({
            'version': version.get('version_number', i + 1),
            'date': version.get('created_at'),
            'nutrition': fingerprint.get('nutrition', {}),
            'ingredients_count': len(fingerprint.get('ingredients', [])),
            'claims': fingerprint.get('claims', []),
            'allergens': fingerprint.get('allergens', [])
        })
    
    return {
        'product_id': product_id,
        'product_name': product.get('name', 'Unknown Product'),
        'total_versions': len(timeline),
        'timeline': timeline
    }