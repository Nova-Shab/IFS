"""
Hauptanwendung für die IFS-Vergleichsplattform
"""

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
from fastapi.middleware.cors import CORSMiddleware
import uvicorn

from .api import router
from .database import init_db

# FastAPI App erstellen
app = FastAPI(
    title="IFS Comparison Platform",
    description="Plattform zum Vergleich von IFS-Versionen und zur automatischen Dokumentgenerierung",
    version="1.0.0",
    docs_url="/api/docs",
    redoc_url="/api/redoc"
)

# CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In Produktion anpassen!
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# API Router einbinden
app.include_router(router)

# Statische Dateien (für Frontend)
app.mount("/static", StaticFiles(directory="static"), name="static")


@app.on_event("startup")
async def startup_event():
    """
    Wird beim Start der Anwendung ausgeführt
    """
    print("🚀 IFS Comparison Platform wird gestartet...")
    init_db()
    print("✅ Datenbank initialisiert")


@app.get("/", response_class=HTMLResponse)
async def root():
    """
    Root-Endpoint - liefert die Frontend-Seite
    """
    with open("templates/index.html", "r", encoding="utf-8") as f:
        return f.read()


if __name__ == "__main__":
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )
