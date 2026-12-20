# Тестирование CURD-операций пользователей
# Проверка создания и получение пользователей
from app.crud.user import (
    create_user,
    get_user,
    get_user_by_email,
    update_user,
    authenticate_user,
    change_password,
    add_favorite,
    remove_favorite,
    get_favorites
)
from app.models.user import User
from app.models.genre import Genre
from app.models.movie import Movie
from app.models.director import Director
from app.schemas.user import UserCreate, Userupdate

def test_create_user(db):
    user_data = UserCreate(
        email="test@example.com",
        password="password123",
        first_name="Юля",
        last_name="Бокова"
        )
    
    user = create_user(db, user_data)
    
    assert user.id is not None
    assert user.email == "test@example.com"
    
def test_get_user(db):
    user_data = UserCreate(
        email="test@example.com",
        password="password123",
        first_name="Юля",
        last_name="Бокова"
    )    
    created_user = create_user(db, user_data)
    
    user = get_user(db, created_user.id)
        
    assert user is not None
    assert user.email == "test@example.com"
    
def test_get_user_by_email(db):
    user_data = UserCreate(
        email="test@example.com",
        password="password123",
        first_name="Юля",
        last_name="Бокова"
    )    
    create_user(db, user_data)
    
    user = get_user_by_email(db, "test@example.com")
    
    assert user is not None
    assert user.email == "test@example.com"
    
def test_update_user(db):
    user_data = UserCreate(
        email="test@example.com",
        password="password123",
        first_name="Юля",
        last_name="Бокова"
        )
    user = create_user(db, user_data)
    
    update_data = Userupdate(first_name="Аня")
    updated_user = update_user(db, user.id, update_data)
    
    assert updated_user.first_name == "Аня"
    
    
def test_authenticate_user(db):
    user_data = UserCreate(
        email="test@example.com",
        password="password123",
        first_name="Юля",
        last_name="Бокова"
    )    
    create_user(db, user_data)
    
    user = authenticate_user(db, "test@example.com", "password123")
    
    assert user is not None
    assert user.email == "test@example.com"        
    
def test_change_password(db):
    user_data = UserCreate(
        email="test@example.com",
        password="password123",
        first_name="Юля",
        last_name="Бокова"
    )    
    user = create_user(db, user_data)
    
    result = change_password(
        db,
        user,
        "password123",
        "newpassword123"
    )
    
    assert result is not None  
    
def test_add_and_remove_favorite(db):
    genre = Genre(name="Комедия")
    director = Director(name=" Тестовый режисер")
    db.add_all([genre, director])
    db.commit()
    db.refresh(genre)
    db.refresh(director)
    
    movie = Movie(
        title="Тестовый фильм",
        year=2025,
        genre_id=genre.id,
        director_id=director.id
    )            
    db.add(movie)
    db.commit()
    db.refresh(movie)
    
    user_data = UserCreate(
        email="test@example.com",
          password="password123",
                first_name="Юля",
                last_name="Бокова"
    )
    user = create_user(db, user_data)
    
    add_favorite(db, user.id, movie.id)
    
    favorites = get_favorites(db, user.id)
    assert len(favorites) == 1
    
    remove_favorite(db, user.id, movie.id)
    
    favorites = get_favorites(db, user.id)
    assert len(favorites) == 0