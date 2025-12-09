from sqlalchemy import Column, Integer,String,Boolean
from .database import Base

COLUMNS = ["id", "title","producer", "genre", "year", "available"]

class Anime(Base):
    __tablename__ = "animes"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    producer = Column(String, nullable=False)
    genre = Column(String, nullable=False)
    year = Column(Integer, nullable=False)
    available = Column(Boolean, default=True)


