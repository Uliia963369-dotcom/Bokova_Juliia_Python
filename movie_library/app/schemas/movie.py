# Pydantic-схемы для фильмов
# Проверка и представление данных о фильмах при работе с API
from pydantic import BaseModel, ConfigDict
 
    
class MovieRead(BaseModel):
    id: int
    title: str
    description: str | None = None
    trailer: str | None = None
    year: int
    rating: float | None = None
    genre_id: int
    director_id: int
    
    model_config = ConfigDict(from_attributes=True)

     
     

          
        
        