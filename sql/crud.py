from sqlalchemy.orm import Session

from .models import Anime

def get_all(db: Session):
    return db.query(Anime).all()

def get_by_id(db: Session, anime_id: int):
    return db.query(Anime).filter(Anime.id == anime_id).first()

def create_anime(db: Session, anime_data: dict):
    new_anime = Anime(**anime_data)
    db.add(new_anime)
    db.commit()
    db.refresh(new_anime)
    return new_anime

def update(db: Session, anime_id: int, anime_data: dict):
    anime = get_by_id(db, anime_id)
    if not anime:
        return None
    for key, value in anime_data.items():
        setattr(anime, key, value)
    db.commit()
    db.refresh(anime)
    return anime

def delete(db: Session, anime_id: int):
    anime = get_by_id(db, anime_id)
    if not anime:
        return None
    db.delete(anime)
    db.commit()
    return anime
