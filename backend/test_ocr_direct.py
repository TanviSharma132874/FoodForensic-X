import sys 
import os 
sys.path.append('.') 
 
from app.services.ocr_parser import OCRParser 
 
# Initialize OCR 
ocr = OCRParser() 
 
# FIND YOUR LATEST IMAGE 
temp_dir = "temp_uploads" 
if os.path.exists(temp_dir): 
    files = os.listdir(temp_dir) 
    print("?? Files in temp_uploads:") 
    for f in files: 
        print(f"  - {f}") 
    print("\n" + "="*60) 
 
# Use the most recent image 
image_files = [f for f in os.listdir(temp_dir) if f.endswith(('.jpg', '.png', '.jpeg'))] 
if image_files: 
    # Sort by modification time (newest first) 
    image_files.sort(key=lambda x: os.path.getmtime(os.path.join(temp_dir, x)), reverse=True) 
    image_path = os.path.join(temp_dir, image_files[0]) 
    print(f"?? Testing with: {image_files[0]}") 
else: 
    print("? No images found in temp_uploads!") 
    print("Please upload an image first through the web interface") 
    import sys; sys.exit(1) 
 
print("\n" + "="*60) 
print("?? TESTING OCR") 
print("="*60) 
 
result = ocr.parse_label(image_path) 
 
print(f"\n?? Text extracted ({len(result['text'])} characters):") 
print("-" * 60) 
print(result['text'][:1500] if result['text'] else "NO TEXT EXTRACTED") 
print("-" * 60) 
 
print(f"\n?? Nutrition Found: {result['nutrition']}") 
print(f"?? Ingredients Found: {result['ingredients']}") 
print(f"?? Claims Found: {result['claims']}") 
print(f"?? Allergens Found: {result['allergens']}") 
print(f"?? Barcode: {result.get('barcode', 'None')}") 
 
if result.get('error'): 
    print(f"\n? Error: {result['error']}") 
