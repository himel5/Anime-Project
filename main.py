from fastapi import FastAPI
from routes.Anime_routes import anime_router
from sql.database import Base, engine

app = FastAPI(
    title="Simple Anime Management API using FastAPI & SQLAlchemy",
    version="1.0.0"
)

Base.metadata.create_all(bind=engine)

@app.get("/")
def home():
    return {"message": "Welcome to the Anime Management API. Visit /docs to explore!"}

app.include_router(anime_router)

