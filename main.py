from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
import models, schemas, crud
from database import SessionLocal, engine
from geopy.distance import geodesic

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

# DB dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Create
@app.post("/addresses/")
def create_address(address: schemas.AddressCreate, db: Session = Depends(get_db)):
    return crud.create_address(db, address)

# Get all
@app.get("/addresses/")
def get_addresses(db: Session = Depends(get_db)):
    return crud.get_addresses(db)

# Delete
@app.delete("/addresses/{id}")
def delete_address(id: int, db: Session = Depends(get_db)):
    crud.delete_address(db, id)
    return {"message": "Deleted"}

# Filter by distance
@app.get("/addresses/nearby/")
def nearby(lat: float, lon: float, distance: float, db: Session = Depends(get_db)):
    all_addresses = crud.get_addresses(db)

    result = []
    for addr in all_addresses:
        if geodesic((lat, lon), (addr.latitude, addr.longitude)).km <= distance:
            result.append(addr)

    return result