from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from db_models import Base

engine = create_engine("sqlite:///library.db", echo=True)
SessionLocal = sessionmaker(bind=engine)

def init_db():
    Base.metadata.create_all(engine)
