from fastapi import FastAPI
from typing import Optional
app = FastAPI()

@app.get("/books/{book_id}")
def specific_book(book_id: int, q: Optional[str] = None, limit: int = 10):
     return {
        "book_id": book_id,
        "q": q,
        "limit": limit
    }