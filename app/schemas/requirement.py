from pydantic import BaseModel, ConfigDict
from datetime import datetime
from typing import Optional
from app.models.requirement import CriticalityLevel, ChangeStatus


class RequirementBase(BaseModel):
    requirement_id: str
    chapter: str
    title: str
    category: str
    requirement_summary: str
    risk_area: Optional[str] = None
    criticality: CriticalityLevel = CriticalityLevel.MEDIUM


class RequirementRead(RequirementBase):
    id: int
    version_id: int
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


class RequirementChangeRead(BaseModel):
    id: int
    old_requirement_id: Optional[int] = None
    new_requirement_id: Optional[int] = None
    change_status: ChangeStatus
    change_description: Optional[str] = None
    new_requirement: Optional[RequirementRead] = None
    old_requirement: Optional[RequirementRead] = None

    model_config = ConfigDict(from_attributes=True)
