from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = "sqlite:///./books.db"

engine = create_engine( # DB연결
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

sessionlocal = sessionmaker( #세션생성
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()  #모델 상속 기반

def get_db():
    db = sessionlocal()
    try:
        yield db

    finally:
        db.close()