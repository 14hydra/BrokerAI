from fastapi import FastAPI
from database import SessionLocal, engine
from models import Base, ParsedEmail
from extract import extract_freight_data
import json

Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.post("/ingest")
def ingest_email(payload: dict):
    db = SessionLocal()

    extracted = extract_freight_data(payload["body"])
    data = json.loads(extracted)

    email = ParsedEmail(
        sender=payload["sender"],
        subject=payload["subject"],
        raw_body=payload["body"],
        rate=data.get("rate"),
        equipment=data.get("equipment"),
        pickup=data.get("pickup"),
        dropoff=data.get("dropoff"),
    )

    db.add(email)
    db.commit()

    return {"status": "stored"}

@app.get("/emails")
def list_emails():
    db = SessionLocal()
    return db.query(ParsedEmail).all()

'''
cd backend
pip install -r requirements.txt
uvicorn main:app --reload

cd frontend
npm install
npm run dev

'''
