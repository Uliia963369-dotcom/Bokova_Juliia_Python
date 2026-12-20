# Pydantic-схемы для жанров
# Проверка и представление данных о жанрах фильмов
from pydantic import BaseModel, ConfigDict
 
    
class GenreRead(BaseModel):
    id: int
    name: str
    
    
    model_config = ConfigDict(from_attributes=True)

     
     