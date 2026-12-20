# Маршруты для работы с избранными фильмами
# Добавление и удаление фильмов из избранного
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session


from app.database import get_db
from app.api.dependencies import get_current_user
from app.crud.user import add_favorite, remove_favorite, get_favorites
from app.crud.movie import get_movie
from app.models.user import User

router = APIRouter(
    prefix="/favorites", 
    tags=["Избранное"]
)

@router.post(
    "/movies/{movie_id}",
    summary="Добавить фильмы в избранное",
    description=(
        "Добавляет фильмы в избранное авторизированного пользователя "
        "по идентификатору фильма"
        )
    )
def add_movie_to_favorites(
    movie_id: int,
    db: Session = Depends(get_db),
    current_user: User =  Depends(get_current_user)
):
    movie = get_movie(db, movie_id)
    
    if movie is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Фильм не найден",
        )
    favorites = get_favorites(db, current_user.id)    
      
    if any(item.id == movie_id for item in favorites):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Фильм уже находится в избранном",
            )
            
    add_favorite(db, current_user.id, movie_id) 
        
    return {"massage": "Фильм добавлен в избранное"}    
     

@router.delete(
    "/movies/{movie_id}",
    summary="Удалить фильм из избранного",
    description=(
        "Удаляет фильм из избранного авторизированного пользователя "
        "по идентификатору фильма"
    )
)
def delete_movie_from_favorites(
    movie_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    favorite = remove_favorite(db,current_user.id, movie_id)
    
    if favorite is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Фильм не найден в избранном"
        )
    return {"massage": "Фильм удален из избранного"}    
    
    