import cv2
import numpy as np
from PIL import Image
import pytesseract
import re
import logging
import os

# Set Tesseract path
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class OCRParser:
    def __init__(self):
        self.ready = self._check_tesseract()
        if self.ready:
            logger.info("✅ Tesseract OCR initialized successfully")
        else:
            logger.warning("⚠️ Tesseract not found.")
    
    def _check_tesseract(self):
        try:
            import subprocess
            result = subprocess.run(
                [pytesseract.pytesseract.tesseract_cmd, '--version'],
                capture_output=True,
                text=True,
                timeout=5
            )
            return result.returncode == 0
        except:
            return False
    
    def extract_text(self, image_path):
        try:
            if not self.ready:
                return "Tesseract not available."
            
            image = Image.open(image_path)
            
            if image.mode != 'L':
                image = image.convert('L')
            
            from PIL import ImageEnhance
            enhancer = ImageEnhance.Contrast(image)
            image = enhancer.enhance(2.0)
            
            text = pytesseract.image_to_string(
                image,
                lang='eng',
                config='--psm 6'
            )
            
            logger.info(f"Extracted {len(text)} characters")
            return text
            
        except Exception as e:
            logger.error(f"OCR failed: {e}")
            return ""
    
    def parse_nutrition(self, text):
        nutrition = {}
        
        patterns = {
            'calories': r'(?:Calories|Cal)[\s:]+(\d+\.?\d*)',
            'total_fat': r'(?:Total Fat|Fat)[\s:]+(\d+\.?\d*)\s*(?:g)',
            'sodium': r'(?:Sodium)[\s:]+(\d+\.?\d*)\s*(?:mg)',
            'protein': r'(?:Protein)[\s:]+(\d+\.?\d*)\s*(?:g)',
            'total_carbohydrate': r'(?:Total Carbohydrate|Carbohydrates)[\s:]+(\d+\.?\d*)\s*(?:g)',
            'dietary_fiber': r'(?:Dietary Fiber|Fiber)[\s:]+(\d+\.?\d*)\s*(?:g)',
            'sugars': r'(?:Sugars)[\s:]+(\d+\.?\d*)\s*(?:g)',
        }
        
        for key, pattern in patterns.items():
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                try:
                    value = match.group(1)
                    if value.replace('.', '').isdigit():
                        nutrition[key] = float(value)
                except:
                    pass
        
        return nutrition
    
    def extract_ingredients(self, text):
        ingredients = []
        
        patterns = [
            r'(?:Ingredients|INGREDIENTS)[\s:]+([^\.]+)',
            r'(?:Ingredients|INGREDIENTS)[\s:]+([^,\n]+(?:,[^,\n]+)+)',
        ]
        
        for pattern in patterns:
            match = re.search(pattern, text, re.IGNORECASE | re.DOTALL)
            if match:
                ingredients_text = match.group(1).strip()
                parts = [i.strip() for i in ingredients_text.split(',')]
                for item in parts:
                    item = re.sub(r'\([^)]*\)', '', item).strip()
                    if len(item) > 1 and not item.lower().startswith(('contains', 'may contain')):
                        ingredients.append(item)
                if ingredients:
                    break
        
        return ingredients[:20]
    
    def extract_claims(self, text):
        claims = []
        
        claim_list = [
            'GLUTEN FREE', 'NO ARTIFICIAL', 'NO PRESERVATIVES', 
            'NO MSG', 'GUARANTEED FRESH', 'NATURAL', 'ORGANIC',
            'HIGH PROTEIN', 'LOW FAT', 'LOW SUGAR', 'SUGAR FREE',
            'VEGAN', 'VEGETARIAN', 'HEALTHY', 'CRISPY', 'CRUNCHY',
            'TASTY', 'DELICIOUS', '100% NATURAL', 'NO ADDED SUGAR',
            'NO ADDED SALT', 'HEART HEALTHY'
        ]
        
        text_upper = text.upper()
        for claim in claim_list:
            if claim in text_upper:
                claims.append(claim)
        
        return list(set(claims))
    
    def extract_allergens(self, text):
        allergens = []
        allergen_list = [
            'MILK', 'WHEAT', 'SOY', 'EGGS', 'FISH', 
            'SHELLFISH', 'PEANUTS', 'TREE NUTS', 'GLUTEN',
            'SESAME', 'MUSTARD', 'SULFITES', 'PEANUT'
        ]
        
        text_upper = text.upper()
        for allergen in allergen_list:
            if allergen in text_upper:
                allergens.append(allergen.title())
        
        return list(set(allergens))
    
    def extract_barcode(self, text):
        match = re.search(r'(\d{12,13})', text)
        return match.group(1) if match else None
    
    def parse_label(self, image_path):
        logger.info(f"Parsing label: {image_path}")
        
        text = self.extract_text(image_path)
        
        if not text or len(text.strip()) < 5:
            return {
                'text': text,
                'nutrition': {},
                'ingredients': [],
                'claims': [],
                'allergens': [],
                'barcode': None,
                'product_name': None,
                'error': 'No text extracted'
            }
        
        nutrition = self.parse_nutrition(text)
        ingredients = self.extract_ingredients(text)
        claims = self.extract_claims(text)
        allergens = self.extract_allergens(text)
        barcode = self.extract_barcode(text)
        
        product_name = None
        lines = text.split('\n')
        for line in lines[:10]:
            line = line.strip()
            if len(line) > 3 and len(line) < 50 and not any(x in line.lower() for x in ['ingredient', 'nutrition', 'calories', 'serving', 'contains']):
                product_name = line
                break
        
        logger.info(f"Extracted: {len(ingredients)} ingredients, {len(claims)} claims")
        logger.info(f"Product: {product_name}")
        
        return {
            'text': text,
            'nutrition': nutrition,
            'ingredients': ingredients,
            'claims': claims,
            'allergens': allergens,
            'barcode': barcode,
            'product_name': product_name,
            'error': None
        }