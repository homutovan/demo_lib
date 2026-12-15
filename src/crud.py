from typing import List, Optional
from sqlalchemy.orm import Session
from src import models, schemas


# ========== Author ==========
def create_author(db: Session, data: schemas.AuthorCreate) -> models.Author:
    author = models.Author(**data.model_dump())
    db.add(author)
    db.commit()
    db.refresh(author)
    return author


def get_author(db: Session, author_id: int) -> Optional[models.Author]:
    return db.query(models.Author).filter(models.Author.id == author_id).first()


def get_authors(db: Session, skip: int = 0, limit: int = 100) -> List[models.Author]:
    return db.query(models.Author).offset(skip).limit(limit).all()


def update_author(db: Session, author_id: int, data: schemas.AuthorUpdate) -> Optional[models.Author]:
    author = get_author(db, author_id)
    if not author:
        return None
    for key, value in data.model_dump(exclude_unset=True).items():
        setattr(author, key, value)
    db.commit()
    db.refresh(author)
    return author


def delete_author(db: Session, author_id: int) -> bool:
    author = get_author(db, author_id)
    if not author:
        return False
    db.delete(author)
    db.commit()
    return True


# ========== Genre ==========
def create_genre(db: Session, data: schemas.GenreCreate) -> models.Genre:
    genre = models.Genre(**data.model_dump())
    db.add(genre)
    db.commit()
    db.refresh(genre)
    return genre


def get_genre(db: Session, genre_id: int) -> Optional[models.Genre]:
    return db.query(models.Genre).filter(models.Genre.id == genre_id).first()


def get_genres(db: Session, skip: int = 0, limit: int = 100) -> List[models.Genre]:
    return db.query(models.Genre).offset(skip).limit(limit).all()


def update_genre(db: Session, genre_id: int, data: schemas.GenreUpdate) -> Optional[models.Genre]:
    genre = get_genre(db, genre_id)
    if not genre:
        return None
    for key, value in data.model_dump(exclude_unset=True).items():
        setattr(genre, key, value)
    db.commit()
    db.refresh(genre)
    return genre


def delete_genre(db: Session, genre_id: int) -> bool:
    genre = get_genre(db, genre_id)
    if not genre:
        return False
    db.delete(genre)
    db.commit()
    return True


# ========== Book ==========
def create_book(db: Session, data: schemas.BookCreate) -> models.Book:
    genres = db.query(models.Genre).filter(models.Genre.id.in_(data.genre_ids)).all()
    book = models.Book(
        title=data.title,
        year=data.year,
        author_id=data.author_id,
        genres=genres,
    )
    db.add(book)
    db.commit()
    db.refresh(book)
    return book


def get_book(db: Session, book_id: int) -> Optional[models.Book]:
    return db.query(models.Book).filter(models.Book.id == book_id).first()


def get_books(db: Session, skip: int = 0, limit: int = 100) -> List[models.Book]:
    return db.query(models.Book).offset(skip).limit(limit).all()


def update_book(db: Session, book_id: int, data: schemas.BookUpdate) -> Optional[models.Book]:
    book = get_book(db, book_id)
    if not book:
        return None
    payload = data.model_dump(exclude_unset=True)
    genre_ids = payload.pop("genre_ids", None)
    for key, value in payload.items():
        setattr(book, key, value)
    if genre_ids is not None:
        book.genres = db.query(models.Genre).filter(models.Genre.id.in_(genre_ids)).all()
    db.commit()
    db.refresh(book)
    return book


def delete_book(db: Session, book_id: int) -> bool:
    book = get_book(db, book_id)
    if not book:
        return False
    db.delete(book)
    db.commit()
    return True