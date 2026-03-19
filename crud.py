from sqlalchemy.orm import Session
import models

def create_address(db: Session, address):
    db_address = models.Address(**address.dict())
    db.add(db_address)
    db.commit()
    db.refresh(db_address)
    return db_address

def get_addresses(db: Session):
    return db.query(models.Address).all()

def delete_address(db: Session, id: int):
    addr = db.query(models.Address).filter(models.Address.id == id).first()
    db.delete(addr)
    db.commit()