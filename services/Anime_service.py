from sql import crud
from sqlalchemy.orm import Session

def list_anime(db: Session):
    return crud.get_all(db)

def get_anime(db: Session, anime_id: int):
    return crud.get_by_id(db, anime_id)

def create_anime(db: Session, data: dict):
    return crud.create_anime(db, data)

def update_anime(db: Session, anime_id: int, update: dict):
    return crud.update(db, anime_id, update)

def delete_anime(db: Session, anime_id: int):
    return crud.delete(db, anime_id)
