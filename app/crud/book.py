from sqlalchemy.orm import Session
from sqlalchemy import func, extract
from app.models.book import Book
from app.models.record import ReadingRecord
from app.models.category import Category


def create_book(db: Session, book):
    new_book = Book(**book.dict())
    db.add(new_book)
    db.commit()
    db.refresh(new_book)
    return new_book

def search_books(db: Session, title: str):
    return db.query(Book).filter(Book.title.contains(title)).all()

def sort_records(db: Session):
    return db.query(ReadingRecord).order_by(
        ReadingRecord.rating.desc()
    ).all()

def monthly_stats(db: Session, month: int):
    return db.query(func.count(ReadingRecord.id)).filter(
        extract("month", ReadingRecord.read_date) == month
    ).scalar()

def book_detail(db: Session):
    return db.query(
        Book.title,
        Category.name
    ).join(Category).all()