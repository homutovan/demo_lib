from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from src import crud, schemas
from src.database import get_db


router = APIRouter(prefix="/genres", tags =["genres"])

@router.post("", response_model=schemas.GenreOut, status_code=status.HTTP_201_CREATED)
def create_genre(genre: schemas.GenreCreate, db: Session = Depends(get_db)):
    return crud.create_genre(db, genre)


@router.get("",response_model=list[schemas.GenreOut])
def list_genres(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_genres(db, skip=skip, limit=limit)


@router.get("/{genre_id}", response_model=schemas.GenreOut)
def get_genre(genre_id: int, db: Session = Depends(get_db)):
    genre = crud.get_genre(db, genre_id)
    if not genre:
        raise HTTPException(status_code=404, detail="Genre not found")
    return genre


@router.put("/{genre_id}", response_model=schemas.GenreOut)
def update_genre(genre_id: int, data: schemas.GenreUpdate, db: Session = Depends(get_db)):
    genre = crud.update_genre(db, genre_id, data)
    if not genre:
        raise HTTPException(status_code=404, detail="Genre not found")
    return genre


@router.delete("/{genre_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_genre(genre_id: int, db: Session = Depends(get_db)):
    if not crud.delete_genre(db, genre_id):
        raise HTTPException(status_code=404, detail="Genre not found")
