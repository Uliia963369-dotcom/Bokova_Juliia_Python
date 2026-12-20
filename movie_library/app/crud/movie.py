# CRUD-операции для фильмов
# Получение списка фильмов, поиск, фильтрация и пагинация

from sqlalchemy.orm import Session

from app.models.movie import Movie

def get_movie(db: Session, movie_id: int):
    return db.query(Movie).filter(Movie.id == movie_id).first()

def get_movies(
    db: Session,
    skip: int = 0,
    limit: int = 12,
    status: str | None = None,
    query_text: str | None = None,
    genre_id: int | None = None,
    director_id: int | None = None,
    year: int | None = None
) :
    query = db.query(Movie)
    
    if status == "new":
        query = query.order_by(Movie.year.desc())
        
    if query_text: 
        query = query.filter(Movie.title.ilike(f"%{query_text}%")) 
    
    if genre_id: 
        query = query.filter(Movie.genre_id == genre_id) 
        
    if director_id: 
                query = query.filter(Movie.director_id == director_id) 
    
    if year: 
         query = query.filter(Movie.year == year) 
                                
                        
    return query.offset(skip).limit(limit).all()    

