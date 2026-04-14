from sqlalchemy import Column, Integer, String
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class Census(Base):
    __tablename__ = "census"
    id = Column(Integer, primary_key=True, index=True)
    region = Column(String, index=True)
    population = Column(Integer)
