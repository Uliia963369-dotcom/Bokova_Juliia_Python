# Маршруты для работы с пользователями
# Получение и изменение профиля, смена пароля и просмотр избранного
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session


from app.database import get_db
from app.api.dependencies import get_current_user
from app.crud.user import update_user, change_password, get_favorites
from app.schemas.user import  UserRead, Userupdate, UserChangePassword
from app.models.user import User
from app.schemas.movie import MovieRead

router = APIRouter(
    prefix="/user",
    tags=["Пользователи"]
)

@router.get(
    "/me", 
    response_model=UserRead,
    summary="Получение профиля.",
    description="Возвращает данные авторизированного пользователя."
    )
def read_current_user(
    current_user: User = Depends(get_current_user)
):
    return current_user

@router.patch(
    "/me",
    response_model=UserRead,
    summary="Редактирование профиля",
    description="Изменяет и другие доступные данные авторизированного пользователя"
    )
def edit_current_user(
    user_data: Userupdate,
    db: Session = Depends(get_db),
    current_user: User =  Depends(get_current_user)
):
    return update_user(db, current_user, user_data)

    
@router.put(
    "/me/password",
    summary="Изменение пароля.",
    description=(
        "Изменяет пароль пользователя."
        "Требует текущий новый пароль."
    )
    )
def edit_password(
    password_data: UserChangePassword,
    db: Session = Depends(get_db),
    current_user: User =  Depends(get_current_user)
):
    result = change_password(
        db,
        current_user,
        password_data.current_password,
        password_data.new_password
    )
    
    if not result:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Неверный текущий пароль",
        )
        
    return {"massage": "Пароль успешно изменен"}    
     

@router.get(
    "/me/favorites",
    response_model=list[MovieRead],
    summary="Список избранных фильмов",
    description="Возвращает список фильмов,добавленныхавторизированным пользователем в избранное"
    )
def read_favorites(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return get_favorites(db, current_user.id)     
    
    