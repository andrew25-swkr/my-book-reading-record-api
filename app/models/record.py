from sqlalchemy import Column, Integer, String, Date, ForeignKey
from sqlalchemy.orm import relationship
from app.core.database import Base

class ReadingRecord(Base):
    __tablename__ = "reading_records"

    id = Column(Integer, primary_key=True, index=True)
    rating = Column(Integer)
    memo = Column(String)
    read_date = Column(Date)

    book_id = Column(Integer, ForeignKey("books.id"))

    book = relationship("Book", back_populates="records")