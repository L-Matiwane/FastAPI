from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

import models, schemas
from database import engine, get_db

# Create tables in Neon DB automatically on app startup
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Fintech Lab - Speakers, Talks & Venues API")

# ==================== SPEAKERS CRUD ====================
@app.post("/speakers/", response_model=schemas.SpeakerResponse)
def create_speaker(speaker: schemas.SpeakerCreate, db: Session = Depends(get_db)):
    db_speaker = models.Speaker(**speaker.model_dump())
    db.add(db_speaker)
    db.commit()
    db.refresh(db_speaker)
    return db_speaker

@app.get("/speakers/", response_model=List[schemas.SpeakerResponse])
def get_speakers(db: Session = Depends(get_db)):
    return db.query(models.Speaker).all()

# ==================== TALKS CRUD ====================
@app.post("/talks/", response_model=schemas.TalkResponse)
def create_talk(talk: schemas.TalkCreate, db: Session = Depends(get_db)):
    db_talk = models.Talk(**talk.model_dump())
    db.add(db_talk)
    db.commit()
    db.refresh(db_talk)
    return db_talk

@app.get("/talks/", response_model=List[schemas.TalkResponse])
def get_talks(db: Session = Depends(get_db)):
    return db.query(models.Talk).all()

# ==================== VENUES CRUD (Challenge Extension) ====================
@app.post("/venues/", response_model=schemas.VenueResponse)
def create_venue(venue: schemas.VenueCreate, db: Session = Depends(get_db)):
    db_venue = models.Venue(**venue.model_dump())
    db.add(db_venue)
    db.commit()
    db.refresh(db_venue)
    return db_venue

@app.get("/venues/", response_model=List[schemas.VenueResponse])
def get_venues(db: Session = Depends(get_db)):
    return db.query(models.Venue).all()

@app.delete("/venues/{venue_id}")
def delete_venue(venue_id: int, db: Session = Depends(get_db)):
    venue = db.query(models.Venue).filter(models.Venue.id == venue_id).first()
    if not venue:
        raise HTTPException(status_code=404, detail="Venue not found")
    db.delete(venue)
    db.commit()
    return {"detail": f"Venue {venue_id} deleted successfully"}