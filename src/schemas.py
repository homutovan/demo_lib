from datetime import date
from typing import List, Optional
from pydantic import BaseModel, ConfigDict


# ---------- Author ----------
class AuthorBase(BaseModel):
    name: str
    birth_date: Optional[date] = None


class AuthorCreate(AuthorBase):
    pass


class AuthorUpdate(BaseModel):
    name: Optional[str] = None
    birth_date: Optional[date] = None


class AuthorOut(AuthorBase):
    id: int
    model_config = ConfigDict(from_attributes=True)


# ---------- Genre ----------
class GenreBase(BaseModel):
    name: str


class GenreCreate(GenreBase):
    pass


class GenreUpdate(BaseModel):
    name: Optional[str] = None


class GenreOut(GenreBase):
    id: int
    model_config = ConfigDict(from_attributes=True)


# ---------- Book ----------
class BookBase(BaseModel):
    title: str
    year: Optional[int] = None
    author_id: int


class BookCreate(BookBase):
    genre_ids: List[int] = []


class BookUpdate(BaseModel):
    title: Optional[str] = None
    year: Optional[int] = None
    author_id: Optional[int] = None
    genre_ids: Optional[List[int]] = None


class BookOut(BaseModel):
    id: int
    title: str
    year: Optional[int] = None
    author: AuthorOut
    genres: List[GenreOut] = []
    model_config = ConfigDict(from_attributes=True)