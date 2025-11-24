from typing import List
from sqlalchemy import String, Integer, ForeignKey, Text, Enum as SQLEnum
from sqlalchemy.orm import Mapped, mapped_column, relationship
from enum import Enum
from .base import Base, TimestampMixin


class DocumentType(str, Enum):
    """Typen von Dokumenten"""
    SOP = "sop"  # Standard Operating Procedure / Verfahrensanweisung
    FORM = "form"  # Formblatt
    CHECKLIST = "checklist"  # Checkliste
    WORK_INSTRUCTION = "work_instruction"  # Arbeitsanweisung
    RECORD = "record"  # Aufzeichnung
    POLICY = "policy"  # Richtlinie


class DocumentTemplate(Base, TimestampMixin):
    """
    Ein generiertes Dokumenttemplate
    """
    __tablename__ = "document_templates"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)

    # Dokumenttyp
    document_type: Mapped[DocumentType] = mapped_column(
        SQLEnum(DocumentType),
        nullable=False
    )

    # Titel des Dokuments
    title: Mapped[str] = mapped_column(String(500), nullable=False)

    # Code/Nummer (z.B. "SOP-WE-001")
    code: Mapped[str] = mapped_column(String(100), unique=True, nullable=True)

    # Generierter Template-Text (Markdown)
    template_content: Mapped[str] = mapped_column(Text, nullable=False)

    # Für welche Branche und Prozess wurde es generiert?
    industry_id: Mapped[int] = mapped_column(Integer, ForeignKey("industries.id"), nullable=False)
    process_id: Mapped[int] = mapped_column(Integer, ForeignKey("processes.id"), nullable=False)

    # Ist es von neuen/geänderten Anforderungen betroffen?
    has_new_requirements: Mapped[bool] = mapped_column(default=False)
    has_changed_requirements: Mapped[bool] = mapped_column(default=False)

    # Relationships
    industry: Mapped["Industry"] = relationship("Industry")
    process: Mapped["Process"] = relationship("Process")
    requirement_links: Mapped[List["TemplateRequirement"]] = relationship(
        "TemplateRequirement",
        back_populates="template",
        cascade="all, delete-orphan"
    )

    def __repr__(self):
        return f"<DocumentTemplate(id={self.id}, title='{self.title}')>"


class TemplateRequirement(Base):
    """
    Verknüpfung zwischen einem Dokumenttemplate und den relevanten Requirements
    """
    __tablename__ = "template_requirements"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    template_id: Mapped[int] = mapped_column(Integer, ForeignKey("document_templates.id"), nullable=False)
    requirement_id: Mapped[int] = mapped_column(Integer, ForeignKey("requirements.id"), nullable=False)

    # Relationships
    template: Mapped["DocumentTemplate"] = relationship("DocumentTemplate", back_populates="requirement_links")
    requirement: Mapped["Requirement"] = relationship("Requirement")

    def __repr__(self):
        return f"<TemplateRequirement(template_id={self.template_id}, requirement_id={self.requirement_id})>"
