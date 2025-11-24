from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
from .models.base import Base
import os

# SQLite-Datenbankpfad
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./ifs_platform.db")

# Engine erstellen
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False} if DATABASE_URL.startswith("sqlite") else {},
    echo=False  # True für SQL-Debugging
)

# Session Factory
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def get_db() -> Session:
    """
    Dependency für FastAPI, um eine Datenbank-Session zu erhalten
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def init_db():
    """
    Erstellt alle Tabellen in der Datenbank
    """
    Base.metadata.create_all(bind=engine)
    print("✓ Datenbank-Tabellen wurden erstellt")


def drop_db():
    """
    Löscht alle Tabellen (nur für Entwicklung!)
    """
    Base.metadata.drop_all(bind=engine)
    print("✓ Datenbank-Tabellen wurden gelöscht")
