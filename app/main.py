from fastapi.responses import RedirectResponse
from fastapi import FastAPI
from app.routes import router as weather_router

app = FastAPI(title="Delhi Weather API")

@app.get("/")
def home():
    return RedirectResponse(url="/docs")

app.include_router(weather_router)
