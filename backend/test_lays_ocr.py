import sys
sys.path.append('.')
from app.services.ocr_parser import OCRParser

# Initialize OCR
ocr = OCRParser()

# TEST: Use your Lays image path
image_path = "temp_uploads/your_lays_front.jpg"  # CHANGE THIS!

print("=== TESTING OCR ON YOUR IMAGE ===")
result = ocr.parse_label(image_path)

print(f"\n📝 Text extracted ({len(result['text'])} chars):")
print("=" * 60)
print(result['text'][:1000])
print("=" * 60)

print(f"\n📊 Nutrition: {result['nutrition']}")
print(f"🧪 Ingredients: {result['ingredients']}")
print(f"📋 Claims: {result['claims']}")
print(f"⚠️ Allergens: {result['allergens']}")