from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from app.routes import scan, products, investigate
from app.routes import donations, nutritionist, substitution, prices, sustainability

# Create FastAPI app
app = FastAPI(
    title="🔬 FoodForensic X API",
    description="AI-Powered Food Integrity & Product Change Intelligence",
    version="2.0.0"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ============================================
# INCLUDE ALL ROUTES
# ============================================

# Core Routes
app.include_router(scan.router, prefix="/api")
app.include_router(products.router, prefix="/api")
app.include_router(investigate.router, prefix="/api")

# NEW FEATURE ROUTES
app.include_router(donations.router, prefix="/api")        # Food Rescue Network
app.include_router(nutritionist.router, prefix="/api")     # AI Nutritionist
app.include_router(substitution.router, prefix="/api")     # Smart Substitution
app.include_router(prices.router, prefix="/api")           # Price Tracker
app.include_router(sustainability.router, prefix="/api")   # Carbon Footprint

# ============================================
# ROOT ENDPOINT
# ============================================

@app.get("/")
async def root():
    return {
        "name": "FoodForensic X",
        "version": "2.0.0",
        "status": "running",
        "features": {
            "core": {
                "/api/scan": "POST - Scan product",
                "/api/products/{id}": "GET - Get product",
                "/api/investigate/{id}": "GET - Investigate product",
                "/api/investigate/compare/{id1}/{id2}": "GET - Compare products"
            },
            "new_features": {
                "/api/donations/create": "POST - Create food donation",
                "/api/donations/ngos": "GET - List NGOs",
                "/api/nutritionist/analyze": "POST - Analyze product for user",
                "/api/nutritionist/chat": "POST - Chat with AI nutritionist",
                "/api/substitution/find": "POST - Find ingredient substitutions",
                "/api/prices/track": "POST - Track product prices",
                "/api/prices/best-deals": "GET - Get best deals",
                "/api/sustainability/calculate": "POST - Calculate carbon footprint"
            }
        },
        "endpoints": {
            "/api/scan": "POST - Scan product",
            "/api/products/{id}": "GET - Get product",
            "/api/investigate/{id}": "GET - Investigate product",
            "/api/investigate/compare/{id1}/{id2}": "GET - Compare products",
            "/api/donations/create": "POST - Create food donation",
            "/api/donations/ngos": "GET - List NGOs",
            "/api/nutritionist/analyze": "POST - Analyze product for user",
            "/api/nutritionist/chat": "POST - Chat with AI nutritionist",
            "/api/substitution/find": "POST - Find ingredient substitutions",
            "/api/prices/track": "POST - Track product prices",
            "/api/prices/best-deals": "GET - Get best deals",
            "/api/sustainability/calculate": "POST - Calculate carbon footprint"
        }
    }

# ============================================
# HEALTH CHECK
# ============================================

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

# ============================================
# GLOBAL EXCEPTION HANDLER
# ============================================

@app.exception_handler(Exception)
async def global_exception_handler(request, exc):
    return JSONResponse(
        status_code=500,
        content={
            "error": "Internal server error",
            "detail": str(exc)
        }
    )

# ============================================
# RUN
# ============================================

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)