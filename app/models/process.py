from typing import List
from sqlalchemy import String, Integer, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship
from .base import Base, TimestampMixin


class Process(Base, TimestampMixin):
    """
    Prozess/Prozessbereich (z.B. Wareneingang, Produktion, Reinigung)
    """
    __tablename__ = "processes"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(200), unique=True, nullable=False)
    description: Mapped[str] = mapped_column(Text, nullable=True)
    code: Mapped[str] = mapped_column(String(50), unique=True, nullable=True)  # z.B. "WE", "PROD"
    category: Mapped[str] = mapped_column(String(100), nullable=True)  # z.B. "Produktion", "Support"

    # Relationships
    mappings: Mapped[List["RequirementMapping"]] = relationship(
        "RequirementMapping",
        back_populates="process",
        cascade="all, delete-orphan"
    )

    def __repr__(self):
        return f"<Process(id={self.id}, name='{self.name}')>"
