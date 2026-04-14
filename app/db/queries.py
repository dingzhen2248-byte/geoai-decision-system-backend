from sqlalchemy.orm import Session
from .models import Census

def get_census_by_region(db: Session, region: str):
    return db.query(Census).filter(Census.region == region).first()
