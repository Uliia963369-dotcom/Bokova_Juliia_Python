# Модель пользователя
from sqlalchemy import Column, ForeignKey, Integer, String
from sqlalchemy.orm import relationship

from app.database import Base

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, nullable=False, unique=True)
    hashed_password = Column(String, nullable=False)
    first_name = Column(String,nullable=False)
    last_name = Column(String, nullable=False)
    favorite_genre_id = Column(
        Integer,
        ForeignKey("genres.id"),
        nullable=True,
    )
    
    favorite_genre = relationship("Genre",
                                  back_populates="users"
                                  )
    favorites = relationship(
        "Favorite",
        back_populates="user",
        cascade="all, delete-orphan",
    )