from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

from core.config import db_url


# connection engine
engine = create_engine(db_url)

# to give each request its own session with db
# false so that we can control when to change
SessionLocal = sessionmaker(autocommit=False, autoFlush=False, bind=engine)


class Base(DeclarativeBase):
    '''to inherit features from it'''
    pass



def get_db():
    with SessionLocal() as db:
        yield db