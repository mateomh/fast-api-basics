from fastapi import Body, FastAPI

BOOKS = [
    {"title": "Title 1", "author": "Author 1", "category": "Science"},
    {"title": "Title 2", "author": "Author 2", "category": "Science"},
    {"title": "Title 3", "author": "Author 3", "category": "History"},
    {"title": "Title 4", "author": "Author 4", "category": "Math"},
    {"title": "Title 5", "author": "Author 5", "category": "Math"},
    {"title": "Title 6", "author": "Author 2", "category": "Math"},
]

app = FastAPI()

@app.get('/books')
async def get_all_books():
    return BOOKS

# * Path parameters
# @app.get('/books/{id}/{id2}')
# async def get_one_book(id, id2):
#     return {"id": id, "id2": id2 }
@app.get('/books/{book_title}')
async def get_one_book(book_title: str):
    for book in BOOKS:
        if book['title'].casefold() == book_title.casefold():
            return book
    
    return {"error": "book not found"}

# * Query parameters
# @app.get('/books/')
# async def get_some_books(category: str, author: str):
#     books = []
#     for book in BOOKS:
#         if book['category'].casefold() == category.casefold() or book['author'].casefold() == author.casefold():
#             books.append(book)
    
#     return books

@app.get('/books/')
async def get_some_books(author: str):
    books = []
    for book in BOOKS:
        if book['author'].casefold() == author.casefold():
            books.append(book)
    
    return books


@app.post('/books')
async def create_new_book(new_book=Body()):
    BOOKS.append(new_book)


@app.put('/books')
async def update_books(updated_book=Body()):
    for book in BOOKS:
        if book['title'].casefold() == updated_book['title'].casefold():
            book = updated_book


@app.delete('/books/{book_title}')
async def delete_book(book_title: str):
    for i in range(len(BOOKS)):
        if BOOKS[i]['title'].casefold() == book_title.casefold():
            BOOKS.pop(i)
            break

