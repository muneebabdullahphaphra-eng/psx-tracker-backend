from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import scraper

app = FastAPI(title="PSX Tracker API")

# Enable CORS for the Flutter frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"message": "PSX Tracker API is running."}

@app.get("/api/price/{symbol}")
def get_price(symbol: str):
    """
    Fetch the live price of a specific symbol from the PSX.
    """
    try:
        price_str = scraper.get_stock_price(symbol.upper())
        if "Error" in price_str or "not found" in price_str:
            raise HTTPException(status_code=404, detail=price_str)
        
        return {"symbol": symbol.upper(), "price": price_str}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    # Run the server locally on port 8000
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
