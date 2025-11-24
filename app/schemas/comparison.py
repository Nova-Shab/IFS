from pydantic import BaseModel
from typing import List
from .requirement import RequirementRead, RequirementChangeRead


class CompareVersionsRequest(BaseModel):
    """Request für den Versionsvergleich"""
    old_version_id: int
    new_version_id: int


class VersionComparisonSummary(BaseModel):
    """Zusammenfassung des Versionsvergleichs"""
    new_count: int
    changed_count: int
    removed_count: int
    same_count: int
    total_old: int
    total_new: int


class CompareVersionsResponse(BaseModel):
    """Response mit Versionsvergleich"""
    old_version_id: int
    new_version_id: int
    summary: VersionComparisonSummary
    changes: List[RequirementChangeRead]
