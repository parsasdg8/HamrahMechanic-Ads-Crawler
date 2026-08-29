# -*- coding: utf-8 -*-

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import create_engine, Column, Integer, String, DateTime, desc, text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import datetime
import uvicorn

# ==================================================
# Database connection
# ==================================================
# PostgreSQL database connection
# Replace the value below with your own PostgreSQL connection URL.
# Example:
# postgresql://username:password@localhost:5432/database_name
DATABASE_URL = "your_database_url_here"
engine = create_engine(DATABASE_URL, client_encoding='utf8')
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()

# ==================================================
# Database Model
# ==================================================
class AdModel(Base):
    __tablename__ = "ads"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(500))
    price = Column(String(200))
    color = Column(String(100))
    location = Column(String(200))
    mileage = Column(String(100))
    url = Column(String(500), unique=True)
    created_at = Column(DateTime, default=datetime.now)

# ==================================================
# FastAPI setup
# ==================================================
app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/api/ads")
def get_ads():
    db = SessionLocal()
    ads = db.query(AdModel).order_by(desc(AdModel.id)).all()
    db.close()
    
    result = []
    for ad in ads:
        result.append({
            "id": ad.id,
            "title": ad.title if ad.title else "Unknown",
            "price": ad.price if ad.price else "Unknown",
            "color": ad.color if ad.color else "Unknown",
            "location": ad.location if ad.location else "Unknown",
            "mileage": ad.mileage if ad.mileage else "Unknown",
            "url": ad.url if ad.url else "",
            "created_at": ad.created_at.isoformat() if ad.created_at else None
        })
    
    print(f"[API] {len(result)} ads sent")
    return result

@app.get("/api/status")
def get_status():
    db = SessionLocal()
    count = db.query(AdModel).count()
    db.close()
    return {"connected": True, "count": count}

@app.post("/api/clear")
def clear():
    db = SessionLocal()
    deleted = db.query(AdModel).delete()
    # ریست کردن سکانس id
    db.execute(text("ALTER SEQUENCE ads_id_seq RESTART WITH 1"))
    db.commit()
    db.close()
    return {"message": f"{deleted} deleted"}

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)