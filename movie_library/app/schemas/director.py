# Pydantic-схемы для режиссеров
# Проверка и представление данных о режиссерах
from pydantic import BaseModel, ConfigDict
 
    
class DirectorRead(BaseModel):
    id: int
    name: str
    
    model_config = ConfigDict(from_attributes=True)

     
     