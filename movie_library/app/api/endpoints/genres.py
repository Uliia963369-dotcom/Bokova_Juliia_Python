# Маршруты для работы с жанрами фильмов
# Получение списка жанров и информации об отдельном жанре
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session


from app.database import get_db
from app.crud.genre import get_genres, get_genre
from app.schemas.genre import GenreRead

router = APIRouter(
    prefix="/genres",
    tags=["Жанры"]
)

@router.get(
    "/",
    response_model=list[GenreRead],
    summary="Список жанров",
    description="Возвращает список всех жанров фильмов."
    )
def read_genres(
    db: Session = Depends(get_db)
):
    return get_genres(db)


@router.get(
    "/{genre_id}",
    response_model=GenreRead,
    summary="Информация о жанре",
    description="Возвращает информацию о жанре по его идентификатору.")
def read_genre(
    genre_id: int,
    db: Session = Depends(get_db),
):
    genre = get_genre(db, genre_id)
    
    if genre is None:
        raise HTTPException(
            status_code=404,
            detail="Жанр не найден",
        )
    return genre
    
    