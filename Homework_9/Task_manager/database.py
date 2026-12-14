from pathlib import Path

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from Python_IT_Academy.Homework_9.Task_manager.models import Base


BASE_DIR = Path(__file__).resolve().parent

DATABASE_URL = f"sqlite:///{BASE_DIR / 'tasks.db'}"


engine = create_engine(DATABASE_URL, echo=True)


SessionLocal = sessionmaker(
    bind=engine,
    expire_on_commit=False
)


def init_db():
    Base.metadata.create_all(bind=engine)