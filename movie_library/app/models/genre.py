# Модель жанра
from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship

from app.database import Base

class Genre(Base):
    __tablename__ = "genres"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, nullable=False)
    
    
    movies = relationship(
        "Movie",
        back_populates="genre"
        )
    users = relationship(
        "User",
        back_populates="favorite_genre",
    )