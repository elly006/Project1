from fastapi import FastAPI, HTTPException
from typing import List
from uuid import UUID, uuid4
from app.models import Book

app = FastAPI()

books_db = {}

@app.post("/books/", response_model=Book)
def create_book(book: Book):
    book.id = uuid4()
    books_db[book.id] = book
    return book

@app.get("/books/", response_model=List[Book])
def list_books():
    return list(books_db.values())

@app.get("/books/{book_id}", response_model=Book)
def get_book(book_id: UUID):
    book = books_db.get(book_id)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    return book

@app.put("/books/{book_id}", response_model=Book)
def update_book(book_id: UUID, book_update: Book):
    stored_book = books_db.get(book_id)
    if not stored_book:
        raise HTTPException(status_code=404, detail="Book not found")
    updated_book = book_update.copy(update={"id": book_id})
    books_db[book_id] = updated_book
    return updated_book

@app.delete("/books/{book_id}", response_model=dict)
def delete_book(book_id: UUID):
    if book_id not in books_db:
        raise HTTPException(status_code=404, detail="Book not found")
    del books_db[book_id]
    return {"detail": "Book deleted"}
