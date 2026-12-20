# Тестировани е CURD-операций фильмов
# Проверка добавления и получения фильмов из БД
from app.crud.movie import get_movie, get_movies
from app.models.movie import Movie
from app.models.genre import Genre
from app.models.director import Director

def create_test_movies(db):
    genre = Genre(name="Комедия")
    director = Director(name="Тестовый режисер")
    
    db.add_all([genre, director])
    db.commit()
    
    db.refresh(genre)
    db.refresh(director)
    
    movies = [
        Movie(
            title="Первый фильм",
            year=2020,
            rating=7.5,
            genre_id=genre.id,
            director_id=director.id,
            
        ),
        Movie(
            title="Второй фильм",
            year=2025,
            rating=8.5,
            genre_id=genre.id,
            director_id=director.id,
            
        ),
        Movie(
            title="Третий фильм",
            year=2022,
            rating=6.5,
            genre_id=genre.id,
            director_id=director.id,
            
        ),
    ]
    
    db.add_all(movies)
    db.commit()
    
    for movie in movies:
        db.refresh(movie)
        
    return movies

def test_get_movie(db):
    movies = create_test_movies(db)
    
    movie = get_movie(db, movies[0].id) 
    
    assert movie is not None
    assert movie.title == "Первый фильм"
    
def test_get_movies(db):
    create_test_movies(db)
    
    movies = get_movies(db)
    
    assert len(movies) == 3
    
def test_get_movies_pagination(db):
    create_test_movies(db)
    
    movies = get_movies(db, skip=1, limit=1)
    
    assert len(movies) == 1
    
def test_get_movies_new_status(db):
    create_test_movies(db)
    
    movies = get_movies(db, status="new")
    
    assert movies[0].year == 2025    
    assert movies[1].year == 2022
    assert movies[2].year == 2020                