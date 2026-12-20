# Тестирование API фильмов
# Проверка получения списка фильмов  и отдельных фильмов через API
from app.models.genre import Genre 
from app.models.director import Director
from app.models.movie import Movie


def create_test_movie(db):
    genre = Genre(name="Комедия")
    director = Director(name="Тестовый рeжиссер")
    
    db.add_all([genre, director])
    db.commit()
    
    db.refresh(genre)
    db.refresh(director)
    
    movie = Movie(
        title="Тестовый фильм",
        description="Описание тестового фильма",
        year=2025,
        rating=8.5,
        genre_id=genre.id,
        director_id=director.id
    )
    
    db.add(movie)
    db.commit()
    db.refresh(movie)
    
    return movie

def test_get_movies(client, db):
    create_test_movie(db)
    
    response = client.get("/movies/")
    
    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["title"] == "Тестовый фильм"
    
def test_get_movie_by_id(client, db):    
    movie = create_test_movie(db)
    
    response = client.get(f"/movies/{movie.id}") 
    
    assert response.status_code == 200
    assert response.json()["title"] =="Тестовый фильм"
    
def test_get_movie_not_faond(client):    
    response = client.get("/movies/9999")
    
    assert response.status_code == 404
