from pydantic import BaseModel, ConfigDict
from typing import Optional


class ProcessBase(BaseModel):
    name: str
    description: Optional[str] = None
    code: Optional[str] = None
    category: Optional[str] = None


class ProcessRead(ProcessBase):
    id: int

    model_config = ConfigDict(from_attributes=True)
