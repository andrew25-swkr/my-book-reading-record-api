from fastapi import FastAPI, Depends, Query
from sqlalchemy.orm import Session
from sqlalchemy import func, extract

from app.core.database import sessionlocal, engine, Base
from app.models.user import User
from app.models.category import Category
from app.models.book import Book
from app.models.record import ReadingRecord

Base.metadata.create_all(bind=engine)

app = FastAPI()