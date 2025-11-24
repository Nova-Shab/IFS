from typing import List, Optional
from sqlalchemy import String, Integer, ForeignKey, Text, Enum as SQLEnum
from sqlalchemy.orm import Mapped, mapped_column, relationship
from enum import Enum
from .base import Base, TimestampMixin


class CriticalityLevel(str, Enum):
    """Kritikalitätsstufen für Anforderungen"""
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


class ChangeStatus(str, Enum):
    """Status einer Anforderungsänderung"""
    NEW = "new"  # Nur in neuer Version vorhanden
    CHANGED = "changed"  # In beiden Versionen, aber geändert
    REMOVED = "removed"  # Nur in alter Version vorhanden
    SAME = "same"  # Unverändert in beiden Versionen


class Requirement(Base, TimestampMixin):
    """
    Eine einzelne Anforderung innerhalb einer Standardversion
    """
    __tablename__ = "requirements"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    version_id: Mapped[int] = mapped_column(Integer, ForeignKey("standard_versions.id"), nullable=False)

    # Eindeutige ID der Anforderung (z.B. "IFS-FD-4.1.2")
    requirement_id: Mapped[str] = mapped_column(String(100), nullable=False)

    # Kapitel/Abschnitt (z.B. "4.1")
    chapter: Mapped[str] = mapped_column(String(50), nullable=False)

    # Titel der Anforderung
    title: Mapped[str] = mapped_column(String(500), nullable=False)

    # Kategorie (z.B. "Food Safety & Quality", "Resource Management")
    category: Mapped[str] = mapped_column(String(200), nullable=False)

    # Zusammenfassung der Anforderung (NICHT der Originaltext!)
    requirement_summary: Mapped[str] = mapped_column(Text, nullable=False)

    # Risikobereich (z.B. "Hygiene", "Allergen Control", "Traceability")
    risk_area: Mapped[str] = mapped_column(String(200), nullable=True)

    # Kritikalität
    criticality: Mapped[CriticalityLevel] = mapped_column(
        SQLEnum(CriticalityLevel),
        default=CriticalityLevel.MEDIUM
    )

    # Relationships
    version: Mapped["StandardVersion"] = relationship("StandardVersion", back_populates="requirements")
    changes: Mapped[List["RequirementChange"]] = relationship(
        "RequirementChange",
        foreign_keys="RequirementChange.new_requirement_id",
        back_populates="new_requirement",
        cascade="all, delete-orphan"
    )
    mappings: Mapped[List["RequirementMapping"]] = relationship(
        "RequirementMapping",
        back_populates="requirement",
        cascade="all, delete-orphan"
    )

    def __repr__(self):
        return f"<Requirement(id={self.id}, req_id='{self.requirement_id}', title='{self.title[:30]}...')>"


class RequirementChange(Base, TimestampMixin):
    """
    Änderungshistorie zwischen zwei Versionen eines Requirements
    """
    __tablename__ = "requirement_changes"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)

    # Alte Version (kann NULL sein bei NEW)
    old_requirement_id: Mapped[Optional[int]] = mapped_column(
        Integer,
        ForeignKey("requirements.id"),
        nullable=True
    )

    # Neue Version (kann NULL sein bei REMOVED)
    new_requirement_id: Mapped[Optional[int]] = mapped_column(
        Integer,
        ForeignKey("requirements.id"),
        nullable=True
    )

    # Status der Änderung
    change_status: Mapped[ChangeStatus] = mapped_column(
        SQLEnum(ChangeStatus),
        nullable=False
    )

    # Beschreibung der Änderung
    change_description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)

    # Relationships
    old_requirement: Mapped[Optional["Requirement"]] = relationship(
        "Requirement",
        foreign_keys=[old_requirement_id]
    )
    new_requirement: Mapped[Optional["Requirement"]] = relationship(
        "Requirement",
        foreign_keys=[new_requirement_id],
        back_populates="changes"
    )

    def __repr__(self):
        return f"<RequirementChange(id={self.id}, status='{self.change_status}')>"
