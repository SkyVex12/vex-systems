from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase
from ..settings import settings

class Base(DeclarativeBase):
    pass

# NOTE: sync engine for simplicity/reliability.
engine = create_engine(
    settings.database_url,
    pool_pre_ping=True,
    future=True,
)

SessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False)

def init_db() -> None:
    # Import models so metadata is populated
    from . import models  # noqa: F401
    Base.metadata.create_all(bind=engine)
