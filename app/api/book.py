from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas.book import BookCreate
from app.crud.book import create_book, search_books, sort_records, monthly_stats, book_detail

router = APIRouter(prefix="/books", tags=["Books"])

@router.post("/")
def create(book: BookCreate, db: Session = Depends(get_db)):
    return create_book(db, book)

@router.get("/")
def search(title:str, db: Session = Depends(get_db)):
    return search_books(db, title)

@router.get("/records")
def records(db: Session = Depends(get_db)):
    return sort_records(db)

@router.get("/stats")
def stats(month: int, db: Session = Depends(get_db)):
    return monthly_stats(db, month)

@router.get("/detail")
def detail(db: Session = Depends(get_db)):
    return book_detail(db)