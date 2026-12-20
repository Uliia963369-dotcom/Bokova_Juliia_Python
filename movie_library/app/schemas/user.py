# Pydantic-схема для пользователей
# Проверка данных при регистрации, обновлении профиля
# и смене пароля, формирование ответа с данными пользователя
from pydantic import BaseModel, ConfigDict, EmailStr, Field
 
class UserCreate(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8)
    first_name: str
    last_name: str
    favorite_genre_id: int | None = None
     

    
class UserRead(BaseModel):
    id: int
    email: EmailStr
    first_name: str
    last_name: str
    favorite_genre_id: int | None = None     
    
    model_config = ConfigDict(from_attributes=True)
    
class Userupdate(BaseModel):
    email: EmailStr | None = None
    first_name: str | None = None
    last_name: str  | None = None
    favorite_genre_id: int | None = None
    
class UserChangePassword(BaseModel):
    current_password: str   
    email: EmailStr
    new_password: str = Field(min_length=8)
     
     

          
        
        