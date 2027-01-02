from fastapi import FastAPI, Depends
from sqlalchemy import text
from sqlalchemy.orm import Session

from app.database.connection import get_db

app = FastAPI(
    title = "Dr. GPT",
    description= "AI Medical Agent",
)

@app.get("/")
def root():
    return {
        "success": True,
        "message": "Welcome to the Dr. GPT"
    }

@app.get("/health")
def health():
    return {
        "status": "healthy"
    }

@app.get("/health/db")
def database_health(db: Session = Depends(get_db)):
    db.execute(text("SELECT 1"))

    return {
        "success": True,
        "database": "connected"
    }