import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    DATABASE_URL = os.getenv('DATABASE_URL', 'mongodb://localhost:27017/foodforensic')
    SECRET_KEY = os.getenv('SECRET_KEY', 'dev-secret-key')
    DEBUG = os.getenv('DEBUG', 'True').lower() == 'true'
    
    # AI Models
    OCR_MODEL = 'easyocr'
    USE_GPU = False
    
    # FCE Weights - ALL MUST BE FLOAT
    FCE_WEIGHTS = {
        'evidence_strength': 0.35,
        'nutrition_alignment': 0.25,
        'ingredient_alignment': 0.20,
        'historical_consistency': 0.15,
        'contradiction_penalty': 0.05
    }
    
    # Risk thresholds - ALL MUST BE FLOAT/INT
    RISK_THRESHOLDS = {
        'sodium_high': 400,    # mg per serving
        'sugar_high': 15,      # g per serving
        'fat_high': 15,        # g per serving
        'protein_low': 5,      # g per serving
        'fiber_low': 3         # g per serving
    }