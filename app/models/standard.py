from typing import List
from sqlalchemy import String, Integer, ForeignKey, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship
from .base import Base, TimestampMixin


class Standard(Base, TimestampMixin):
    """
    Ein Qualitätsstandard (z.B. IFS Food, IFS Logistics, BRC)
    """
    __tablename__ = "standards"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(200), unique=True, nullable=False)
    description: Mapped[str] = mapped_column(Text, nullable=True)
    organization: Mapped[str] = mapped_column(String(200), nullable=True)  # z.B. "IFS Management GmbH"

    # Relationships
    versions: Mapped[List["StandardVersion"]] = relationship(
        "StandardVersion",
        back_populates="standard",
        cascade="all, delete-orphan"
    )

    def __repr__(self):
        return f"<Standard(id={self.id}, name='{self.name}')>"


class StandardVersion(Base, TimestampMixin):
    """
    Eine Version eines Standards (z.B. IFS Food v7, v8)
    """
    __tablename__ = "standard_versions"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    standard_id: Mapped[int] = mapped_column(Integer, ForeignKey("standards.id"), nullable=False)
    version_number: Mapped[str] = mapped_column(String(50), nullable=False)  # z.B. "7", "8", "7.1"
    release_date: Mapped[str] = mapped_column(String(50), nullable=True)  # z.B. "2023-04"
    description: Mapped[str] = mapped_column(Text, nullable=True)
    is_current: Mapped[bool] = mapped_column(default=False)  # Ist dies die aktuelle Version?

    # Relationships
    standard: Mapped["Standard"] = relationship("Standard", back_populates="versions")
    requirements: Mapped[List["Requirement"]] = relationship(
        "Requirement",
        back_populates="version",
        cascade="all, delete-orphan"
    )

    def __repr__(self):
        return f"<StandardVersion(id={self.id}, version='{self.version_number}')>"
