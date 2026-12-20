# Маршруты для работы с режиссерами
# Получение списка режиссерови и информации об отдельном режиссере
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session


from app.database import get_db
from app.crud.director import get_director, get_directors
from app.schemas.director import DirectorRead

router = APIRouter(
    prefix="/directors",
    tags=["Режисеры"]
)

@router.get(
    "/",
    response_model=list[DirectorRead],
    summary="Список режиссеров",
    description="Возвращает список всех режиссеров фильмов."
    )
def read_directors(
    db: Session = Depends(get_db)
):
    return get_directors(db)


@router.get(
    "/{director_id}",
    response_model=DirectorRead,
    summary="Информация о режиссере",
    description="Возвращает информацию о режисере по его идентификатору."
    )
def read_director(
    director_id: int,
    db: Session = Depends(get_db),
):
    director = get_director(db, director_id)
    
    if director is None:
        raise HTTPException(
            status_code=404,
            detail="Режиссер не найден",
        )
    return director
    
    