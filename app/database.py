from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# PostgreSQL URL format:
# postgresql+psycopg2://username:password@host:port/database_name
SQLALCHEMY_DATABASE_URL = "postgresql+psycopg2://postgres:saadkhan@127.0.0.1:5432/demo"

engine = create_engine(SQLALCHEMY_DATABASE_URL)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
