# Маршруты для работы с фильмами
# Получение списка фильмов, просмотр информации и фильтрация
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session


from app.database import get_db
from app.crud.movie import get_movies, get_movie
from app.schemas.movie import MovieRead

router = APIRouter(
    prefix="/movies",
    tags=["Фильмы"]
)

@router.get(
    "/",
    response_model=list[MovieRead],
    summary="Список фильмов",
    description=(
        "Возвращает список фильмов с пагинацией."
        "Параметр page задает страницу,"
        "status=new позволяет показать новинки."
        )
    )
def read_movies(
    page: int = Query(1, ge=1),
    status: str | None = None,
    query: str | None = None,
    genre_id: int | None = None,
    director_id: int | None = None,
    year: int | None = None,
    db: Session = Depends(get_db),
):
    skip = (page - 1) * 12
    return get_movies(
        db,
        skip=skip,
        limit=12,
        status=status,
        query_text=query,
        genre_id=genre_id,
        director_id=director_id,
        year=year
        
    )

@router.get(
    "/{movie_id}",
    response_model=MovieRead,
    summary="Информация о фильме",
    description=(
        "Возвращает подробную информацию о фильме по его идентификатору."
        "Если фильм не найден возвращает ошибку 404."
        )
    )
def read_movie(
    movie_id: int,
    db: Session = Depends(get_db),
):
    movie = get_movie(db, movie_id)
    
    if movie is None:
        raise HTTPException(
            status_code=404,
            detail="Фильм не найден",
        )
    return movie
    
    