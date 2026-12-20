# Маршруты авторизации и регистрации пользователей.
# Регистрация, вход в систему и обновление токенов.
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from app.database import get_db
from app.crud.user import get_user_by_email, create_user, authenticate_user
from app.schemas.user import UserCreate, UserRead
from app.services.auth import create_asses_token, create_refresh_token, decode_token

router = APIRouter(
    prefix="/auth",
    tags=["Авторизация"]
)

@router.post("/register",
             response_model=UserRead,
             summary="Регистрация пользователя",
             description=("Создает нового пользователя."
             "Принимает email, пароль, имя и фамилию."
             "Возвращает данные зарегестрированного пользователя")
             )
def register(
    user: UserCreate,
    db: Session = Depends(get_db)
):
    existing_user = get_user_by_email(db, user.email)
    
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Пользователь с таким email уже существует"
        )
    
    return create_user(db, user)

@router.post(
    "/login",
    summary="Вход пользователя",
    description=(
        "Проверяет email и пароль пользователя"
        "Возвращает access и refresh JWT-токены.")
    )
def login(
    from_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):
    user = authenticate_user(
        db,
        from_data.username,
        from_data.password
        )
    
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Неверный email или пароль"
        )
    
    access_token = create_asses_token({"sub": str(user.id)})
    refresh_token = create_refresh_token({"sub": str(user.id)})
    return {
        "access_token": access_token,
        "refresh_token": refresh_token,
        "token_type": "bearer"
    }
    
@router.put("/refresh")
def refresh_tokens(refresh_token: str):
    payload = decode_token(refresh_token)
    
    if payload is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Недействительный или просроченный токен"
        )
        
      
    if payload.get("type") != "refresh":
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Требуется refresh-токен"
         )
                
    user_id = payload.get("sub")
    
    if user_id is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Некорректный токен"
            )
                
    
    access_token = create_asses_token({"sub":(user_id)})
    new_refresh_token = create_refresh_token({"sub": str(user_id)})
    return {
        "access_token": access_token,
        "refresh_token": new_refresh_token,
        "token_type": "bearer"
    }    
