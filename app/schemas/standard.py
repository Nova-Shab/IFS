from pydantic import BaseModel, ConfigDict
from datetime import datetime
from typing import List, Optional


class StandardBase(BaseModel):
    name: str
    description: Optional[str] = None
    organization: Optional[str] = None


class StandardCreate(StandardBase):
    pass


class StandardRead(StandardBase):
    id: int
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


class StandardVersionBase(BaseModel):
    version_number: str
    release_date: Optional[str] = None
    description: Optional[str] = None
    is_current: bool = False


class StandardVersionRead(StandardVersionBase):
    id: int
    standard_id: int
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


class StandardWithVersions(StandardRead):
    versions: List[StandardVersionRead] = []

    model_config = ConfigDict(from_attributes=True)
