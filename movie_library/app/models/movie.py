# Модель фильма
from sqlalchemy import Column, ForeignKey, Integer, Float, String, Text
from sqlalchemy.orm import relationship

from app.database import Base

class Movie(Base):
    __tablename__ = "movies"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    description = Column(Text, nullable=True)
    trailer = Column(String,nullable=True)
    year = Column(Integer, nullable=False)
    rating = Column(Float, nullable=True)
    
    genre_id = Column(
        Integer,
        ForeignKey("genres.id"),
        nullable=False
        )
    director_id = Column(
        Integer,
        ForeignKey("directors.id"),
        nullable=False
        )
            
    genre = relationship(
        "Genre",
        back_populates="movies"
        )
    director = relationship(
        "Director", back_populates="movies"
        )
    favorites = relationship(
        "Favorite",
        back_populates="movie",
        cascade="all, delete-orphan",
    )