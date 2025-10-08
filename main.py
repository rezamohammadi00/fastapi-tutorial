from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from books import books

# ==================== App ====================

app = FastAPI()

# ==================== App ====================


# ==================== Helper Functions ====================


def find_book_by_id(book_id: int):
    book = next((book for book in books if book["id"] == book_id), None)
    return book


def delete_book_by_id(book_id: int):
    book = find_book_by_id(book_id)
    if not book:
        return None
    books.remove(book)
    return book


# ==================== Helper Functions ====================


# ==================== Models ====================


# TIP: when create a endpoint that will get data(request body) from the client, we SHOULD create a model for the data.so that we can validate the data and return the data in the correct format.
# the Book is a model for data that we expect to get from the client. in Post /books endpoint
class Book(BaseModel):
    title: str
    author: str
    category: str


# ==================== Models ====================


# ==================== Routes ====================


# TIP: how to create a query parameter? like this: http://127.0.0.1:8000/?category=Fiction
@app.get("/")
async def get_root(category: str | None = None):  # TIP: here category not requore
    if category:
        return {
            "message": "Hello World",
            "category": category.casefold(),
        }  # TIP: casefold() is a method that convert the string to lowercase
    else:
        return {"message": "Hello World"}


# TIP: it is a good practice to put static path (/books) before dynamic path (/books/{book_id}).because if we put the dynamic path first, the static path will never be called.because order define in the code is important.
@app.get("/books")  # TIP: endpoint or route or path are the same thing
async def read_all_books():
    return {"books": books}


@app.get("/books/{book_id}")  # GET request http://127.0.0.1:8000/books/1
async def read_book(book_id: int):
    # type book_id is int                   -> if async def read_book(book_id: str), book_id will be str
    book = find_book_by_id(book_id)
    if book is None:
        raise HTTPException(status_code=404, detail="Book not found")
    return {"book": book}


@app.post("/books")
async def create_book(book: Book):
    # print(type(book)) # <class 'main.Book'>  #by default book(body) is not dict.we need to convert it to dict by model_dump().
    # print(type(book.model_dump())) # <class 'dict'>

    new_book = book.model_dump()
    new_book["id"] = len(books) + 1
    books.append(new_book)

    return {"book": new_book}


@app.delete("/books/{book_id}")
async def delete_book(book_id: int):
    book = delete_book_by_id(book_id)
    if book is None:
        raise HTTPException(status_code=404, detail="Book not found")
    return {"book": None}  # TIP:  None when change to json will be null


# ==================== Routes ====================
