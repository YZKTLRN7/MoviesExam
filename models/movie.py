from typing import Optional
from pydantic import BaseModel


class Genre(BaseModel):
    name: str


class Movie(BaseModel):
    id: int
    name: str
    description: str
    genreId: int
    imageUrl: Optional[str] = None
    price: int
    rating: float
    location: str
    published: bool
    createdAt: str
    genre: Genre


class MoviesResponse(BaseModel):
    movies: list[Movie]
    count: int
    page: int
    pageSize: int
    pageCount: int