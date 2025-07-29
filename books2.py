from fastapi import FastAPI, Body
from pydantic import BaseModel, Field

app = FastAPI()

class Book:
    auto_id: int = 1
    id: int
    title: str
    author: str
    description: str
    rating: int

    def __init__(self, title, author, description,rating):
        self.title = title
        self.author = author
        self.description = description
        self.rating = rating
        self.id = Book.auto_id
        Book.auto_id += 1


class BookRequest(BaseModel):
    title: str = Field(min_length=3)
    author: str = Field(min_length=3)
    description: str = Field(max_length=100)
    rating: int = Field(gt=0, lt=6)


BOOKS = [
    Book('Title 1', 'Robbie', 'The first book', 5),
    Book('Title 2', 'Daniel', 'The second book', 4),
    Book('Title 3', 'Author 1', 'The third book', 3),
    Book('Title 4', 'Author 2', 'The fouth book', 2),
    Book('Title 5', 'Robbie', 'The fifth book', 1),
]


@app.get('/books')
def get_all_books():
    return BOOKS


@app.post('/books')
def create_book(req_body: BookRequest):
    book = Book(**req_body.dict())
    BOOKS.append(book)

    return book