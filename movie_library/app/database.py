# Настройка подключения к БД и сессии
from sqlalchemy import create_engine, inspect, text
from sqlalchemy.orm import DeclarativeBase, sessionmaker

DATABASE_URL = "sqlite:///./movie_library.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False
)

class Base(DeclarativeBase):
    pass

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()    
        
        
def migrate_database():
    inspector = inspect(engine)
    columns = [
        column["name"]
        for column in inspector.get_columns("movies")
    ]
    
    if "genre_id" not in columns:
        with engine.begin() as connection:
            connection.execute(text(
                "ALTER TABLE movies ADD COLUMN genre_id INTEGER REFERENCES genres(id)"
            ))      
            
            movies_count = connection.execute(text(
                "SELECT COUNT(*) FROM movies WHERE genre_id IS NULL"
            )).scalar_one()
            
            if movies_count > 0 :
                genre_id = connection.execute(
                    text("SELECT id FROM genres WHERE name= :name"),
                    {"name": "Без жанра"}
                ).scalar_one_or_none()
                
                if genre_id is None:
                    connection.execute(
                        text("INSERT INTO genres (name) VALUES (:name)"),
                        {"name": "Без жанра"}
                    )
                    genre_id = connection.execute(
                        text("SELECT id FROM genres WHERE name = :name"),
                        {"name": "Без жанра"}
                    ).scalar_one()
                    
            connection.execute(
                text("UPDATE movies SET genre_id = :genre_id WHERE genre_id IS NULL"),
                {"genre_id": genre_id}
            )       