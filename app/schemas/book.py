from sqlalchemy import BaseModel

class BookCreate(BaseModel):
    title: str
    author: str
    user_id: int
    category_id: int

class BookResponse(BookCreate):
    id: int

    class Config:
        orm_mode = True