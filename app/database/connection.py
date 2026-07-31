from typing import Generator
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker
from app.core.config import settings

# Create engine. Pass check_same_thread=False for SQLite.
connect_args = {"check_same_thread": False} if settings.DATABASE_URL.startswith("sqlite") else {}
engine = create_engine(
    settings.DATABASE_URL,
    connect_args=connect_args,
    pool_pre_ping=True
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

def get_db() -> Generator:
    """Dependency generator for database sessions in routers."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def init_db() -> None:
    """Initialize database and create all tables if they don't exist."""
    # Importing models here to register them with Base before calling create_all
    from app.database import models
    Base.metadata.create_all(bind=engine)
    
    # Run postgres migration only if using PostgreSQL
    if not settings.DATABASE_URL.startswith("sqlite"):
        from sqlalchemy import text
        with engine.begin() as conn:
            try:
                conn.execute(text("ALTER TABLE orders ADD COLUMN IF NOT EXISTS verification_code VARCHAR;"))
            except Exception as e:
                print(f"Database migration warning: {str(e)}")
