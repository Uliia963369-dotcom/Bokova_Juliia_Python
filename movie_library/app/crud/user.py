# CRUD-операции для пользователей
# Создание, получение и обьявление данных пользователей
# Проверка пароля и авторизация

from sqlalchemy.orm import Session

from app.models.user import User
from app.schemas.user import UserCreate, Userupdate
from app.core.security import get_password_hash, verify_password

from app.models.favorite import Favorite
from app.models.movie import Movie

def get_user_by_email(db: Session, email: str):
    return db.query(User).filter(User.email == email).first()


def get_user(db: Session, user_id: int):
    return db.query(User).filter(User.id == user_id).first()


def create_user(db: Session, user: UserCreate):
    hashed_password = get_password_hash(user.password)
    
    db_user = User(
        email=user.email,
        hashed_password=hashed_password,
        first_name=user.first_name,
        last_name=user.last_name,
        favorite_genre_id=user.favorite_genre_id,
    )
    
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    
    return db_user

def update_user(db: Session, user_id: int, user: Userupdate):
    db_user = get_user(db, user_id)
    
    if db_user is None:
        return None
    
    update_data = user.model_dump(exclude_unset=True)
    
    for key, value in update_data.items():
        setattr(db_user, key, value)
        
    db.commit()
    db.refresh(db_user)
    
    return db_user    

def add_favorite(db: Session, user_id: int, movie_id: int):
    favorite = Favorite(
        user_id=user_id,
        movie_id=movie_id,
    )
    
    db.add(favorite)
    db.commit()
    db.refresh(favorite)
    
    return favorite

def remove_favorite(db: Session, user_id: int, movie_id: int):
    favorite = (
        db.query(Favorite)
        .filter(
            Favorite.user_id == user_id,
            Favorite.movie_id == movie_id,
        )
        .first()
    )
    
    if favorite is None:
        return None
    
    db.delete(favorite)
    db.commit()
    
    return favorite

def get_favorites(db: Session, user_id: int):
    return (
        db.query(Movie)
        .join(Favorite,Favorite.movie_id == Movie.id)
        .filter(Favorite.user_id == user_id)
        .all()
    )
    
def authenticate_user(db: Session, email: str, password: str):
    user = get_user_by_email(db, email)
    
    if user is None:
        return None
    
    if not verify_password(password, user.hashed_password):
        return None
    
    return user

def change_password(
    db: Session,
    user: User,
    current_password: str,
    new_password: str,
):
    if not verify_password(current_password, user.hashed_password):
        return False
    
    user.hashed_password = get_password_hash(new_password)
    
    db.commit()
    db.refresh(user)
    
    return True