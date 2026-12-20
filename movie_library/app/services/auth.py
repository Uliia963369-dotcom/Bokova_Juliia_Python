# Сервис авторизации пользователей
# Проверка учетных данных, создание и проверка JWT-токеров
# Управление временем действия токеров
from datetime import datetime, timedelta, timezone

import jwt
from jwt.exceptions import InvalidTokenError
 
from app.core.config import SECRET_KEY

ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30
REFRESH_TOKEN_EXPIRE_DAY = 7

def create_asses_token(data: dict)  -> str:
    to_encode = data.copy()
     
    expire = datetime.now(timezone.utc) + timedelta(
        minutes=ACCESS_TOKEN_EXPIRE_MINUTES
    )  
    
    to_encode.update({"exp": expire,
                      "type": "access"
                      })
    
    return jwt.encode(
        to_encode,
        SECRET_KEY,
        algorithm=ALGORITHM
    )
    
def create_refresh_token(data: dict) -> str:
    to_encode = data.copy()
    
    expire = datetime.now(timezone.utc) + timedelta(
        days=REFRESH_TOKEN_EXPIRE_DAY
    )
    
    to_encode.update({"exp": expire,
                      "type": "refresh"
                      })
    
    return jwt.encode(
        to_encode,
        SECRET_KEY,
        algorithm=ALGORITHM,
    )
    
def decode_token(token: str):
        try: 
            return jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM],
        )
        except InvalidTokenError:
            return None