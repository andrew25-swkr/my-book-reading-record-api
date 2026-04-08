from fastapi import FastAPI, Depends, Query
from sqlalchemy.orm import Session
from sqlalchemy import func, extract

from app.core.database import sessionlocal, engine, Base
from app.models.user import User
from app.models.category import Category
from app.models.book import Book
from app.models.record import ReadingRecord
from app.models import user, category, book, record

from app.api import book

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(book.router)