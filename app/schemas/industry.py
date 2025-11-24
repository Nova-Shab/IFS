from pydantic import BaseModel, ConfigDict
from typing import Optional


class IndustryBase(BaseModel):
    name: str
    description: Optional[str] = None
    code: Optional[str] = None


class IndustryRead(IndustryBase):
    id: int

    model_config = ConfigDict(from_attributes=True)
