# Модель для избранного (связь многие-ко-многим)
from sqlalchemy import Column, ForeignKey, Integer
from sqlalchemy.orm import relationship

from app.database import Base

class Favorite(Base):
    __tablename__ = "favorites"
    
    user_id = Column(
        Integer,
        ForeignKey("users.id"),
        primary_key=True
        )
    movie_id = Column(
        Integer,
        ForeignKey("movies.id"),
        primary_key=True,
        )
    
    
    
    user = relationship(
        "User",
        back_populates="favorites"
        )
    movie = relationship(
        "Movie",
        back_populates="favorites"
        )