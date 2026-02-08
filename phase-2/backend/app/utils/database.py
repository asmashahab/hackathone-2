"""Database configuration and session management."""

from sqlmodel import SQLModel, create_engine, Session
from typing import Generator
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Get database URL from environment
DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    raise ValueError("DATABASE_URL environment variable is required")

# Get debug mode
DEBUG = os.getenv("DEBUG", "False").lower() == "true"

# Create database engine
engine = create_engine(
    DATABASE_URL,
    echo=DEBUG,  # Log SQL queries in debug mode
    pool_size=5,
    max_overflow=10,
    pool_pre_ping=True,  # Verify connections before using
)


def create_db_and_tables():
    """Create all database tables."""
    SQLModel.metadata.create_all(engine)


def get_session() -> Generator[Session, None, None]:
    """
    Dependency for database session.

    Yields:
        Database session
    """
    with Session(engine) as session:
        yield session
