# Главный файл приложения
# Создание экземпляра FastAPI
# подключение маршрутов API и инициализация БД
from fastapi import FastAPI

from app.database import engine, Base, migrate_database
from app import models


from app.api.endpoints import (
    auth,
    users,
    movies,
    genres,
    directors,
    favorites
)

Base.metadata.create_all(bind=engine)
migrate_database()

app = FastAPI(
    title="Movie Library API", 
    description="API библиотеки фильмов с регистрацией, авторизацией и избранным",
    version="1.0.0"
)

@app.get("/")
def home():
    return {"message": "Добро пожаловать в Movie Library API"}

app.include_router(auth.router)
app.include_router(users.router)
app.include_router(movies.router)
app.include_router(genres.router)
app.include_router(directors.router)
app.include_router(favorites.router)
