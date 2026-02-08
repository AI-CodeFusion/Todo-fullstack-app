from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from src.core.config import settings

# Create the sync engine with the database URL from settings
engine = create_engine(settings.DATABASE_URL, echo=True)
# Create the session maker
SessionLocal = sessionmaker(engine, expire_on_commit=False)