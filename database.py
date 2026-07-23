import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# Explicitly load the .env file from the current root directory
load_dotenv(dotenv_path=".env")

DATABASE_URL = os.getenv("DATABASE_URL")

# Safety check to catch missing environment variables early
if not DATABASE_URL:
    raise ValueError("DATABASE_URL is not set. Please ensure your .env file is saved and contains DATABASE_URL!")

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()