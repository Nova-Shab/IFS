from sqlalchemy import Integer, ForeignKey, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship
from .base import Base, TimestampMixin


class RequirementMapping(Base, TimestampMixin):
    """
    Zuordnung: Welche Anforderung ist relevant für welche Branche und welchen Prozess?

    Beispiel: Anforderung "Temperaturkontrolle bei Wareneingang" ist relevant für:
    - Industry: Fleischverarbeitung
    - Process: Wareneingang
    """
    __tablename__ = "requirement_mappings"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    requirement_id: Mapped[int] = mapped_column(Integer, ForeignKey("requirements.id"), nullable=False)
    industry_id: Mapped[int] = mapped_column(Integer, ForeignKey("industries.id"), nullable=False)
    process_id: Mapped[int] = mapped_column(Integer, ForeignKey("processes.id"), nullable=False)

    # Relationships
    requirement: Mapped["Requirement"] = relationship("Requirement", back_populates="mappings")
    industry: Mapped["Industry"] = relationship("Industry", back_populates="mappings")
    process: Mapped["Process"] = relationship("Process", back_populates="mappings")

    # Eindeutigkeit sicherstellen: Eine Kombination aus Requirement, Industry, Process darf nur einmal vorkommen
    __table_args__ = (
        UniqueConstraint('requirement_id', 'industry_id', 'process_id', name='_requirement_industry_process_uc'),
    )

    def __repr__(self):
        return f"<RequirementMapping(id={self.id}, req_id={self.requirement_id}, industry_id={self.industry_id}, process_id={self.process_id})>"
