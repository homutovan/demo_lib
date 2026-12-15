from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from src import crud, schemas
from src.database import get_db


router = APIRouter(prefix="/books", tags=["books"])

@router.post("", response_model=schemas.BookOut, status_code=status.HTTP_201_CREATED)
def create_book(book: schemas.BookCreate, db: Session = Depends(get_db)):
    # Проверка существования автора
    if not crud.get_author(db, book.author_id):
        raise HTTPException(status_code=400, detail="Author not found")
    return crud.create_book(db, book)


@router.get("", response_model=list[schemas.BookOut])
def list_books(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_books(db, skip=skip, limit=limit)


@router.get("/{book_id}", response_model=schemas.BookOut)
def get_book(book_id: int, db: Session = Depends(get_db)):
    book = crud.get_book(db, book_id)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    return book


@router.put("/{book_id}", response_model=schemas.BookOut)
def update_book(book_id: int, data: schemas.BookUpdate, db: Session = Depends(get_db)):
    book = crud.update_book(db, book_id, data)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    return book


@router.delete("/{book_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_book(book_id: int, db: Session = Depends(get_db)):
    if not crud.delete_book(db, book_id):
        raise HTTPException(status_code=404, detail="Book not found")