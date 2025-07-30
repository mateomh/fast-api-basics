from fastapi import FastAPI, Path, Query, HTTPException
from pydantic import BaseModel, Field
from starlette import status
from typing import Optional

app = FastAPI()

class Book:
    auto_id: int = 1
    id: int
    title: str
    author: str
    description: str
    rating: int
    published_year: int

    def __init__(self, title, author, description, rating, published_year):
        self.title = title
        self.author = author
        self.description = description
        self.rating = rating
        self.id = Book.auto_id
        self.published_year = published_year
        Book.auto_id += 1


class BookRequest(BaseModel):
    # id: Optional[int] = Field(description='ID not needed on create', default=None)
    title: str = Field(min_length=3)
    author: str = Field(min_length=3)
    description: str = Field(max_length=100)
    rating: int = Field(gt=0, lt=6)
    published_year: int

    model_config = {
        "json_schema_extra": {
            "example": {
                "title": "Test Book",
                "author": "Author 1",
                "description": "Description of the book",
                "rating": 5
            }
        }
    }


BOOKS = [
    Book('Title 1', 'Robbie', 'The first book', 5, 2001),
    Book('Title 2', 'Daniel', 'The second book', 4, 2005),
    Book('Title 3', 'Author 1', 'The third book', 3, 1984),
    Book('Title 4', 'Author 2', 'The fouth book', 2, 1900),
    Book('Title 5', 'Robbie', 'The fifth book', 1, 2022),
]


@app.get('/books', status_code=status.HTTP_200_OK)
def get_all_books():
    return BOOKS


@app.post('/books', status_code=status.HTTP_201_CREATED)
def create_book(req_body: BookRequest):
    book = Book(**req_body.dict())
    BOOKS.append(book)

    return book

@app.get('/books/{book_id}', status_code=status.HTTP_200_OK)
def get_one_book(book_id: int = Path(gt=0)):
    for book in BOOKS:
        if book.id == book_id:
            return book
    
    raise HTTPException(status_code=404, detail='Item not found')
        
@app.get('/books/', status_code=status.HTTP_200_OK)
def filter_books_by_rating(rating: Optional[int] = Query(None, gt=0, lt=6), published_year: Optional[int]= Query(None, gt=1900, lt=2031)):
    books = []
    for book in BOOKS:
        if rating is not None and rating == book.rating:
            books.append(book)
        elif published_year is not None and published_year == book.published_year:
            books.append(book)
    
    return books

@app.put('/books/{book_id}', status_code=status.HTTP_200_OK)
def update_book(book_req: BookRequest, book_id: int = Path(gt=0)):
    book_changed = False

    for book in BOOKS:
        if book_id == book.id:
            book = Book(**book_req.dict())
            book_changed = True
            break

    if not book_changed:
        raise HTTPException(status_code=404, detail='Item not found')

@app.delete('/books/{book_id}', status_code=status.HTTP_204_NO_CONTENT)
def delete_book(book_id: int = Path(gt=0)):
    book_changed = False

    for i in range(len(BOOKS)):
        if BOOKS[i].id == book_id:
            BOOKS.pop(i)
            book_changed = True
            break

    if not book_changed:
        raise HTTPException(status_code=404, detail='Item not found')