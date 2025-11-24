from pydantic import BaseModel, ConfigDict
from typing import List
from app.models.document import DocumentType


class DocumentTemplateRead(BaseModel):
    id: int
    document_type: DocumentType
    title: str
    code: str | None
    template_content: str
    industry_id: int
    process_id: int
    has_new_requirements: bool
    has_changed_requirements: bool

    model_config = ConfigDict(from_attributes=True)


class GenerateDocumentsRequest(BaseModel):
    """Request für die Dokumentgenerierung"""
    standard_id: int
    old_version_id: int
    new_version_id: int
    industry_ids: List[int]
    process_ids: List[int]


class GeneratedDocument(BaseModel):
    """Ein generiertes Dokument"""
    document_type: str
    title: str
    code: str | None
    content: str
    industry_name: str
    process_name: str
    has_new_requirements: bool
    has_changed_requirements: bool
    relevant_requirements: List[str]  # IDs der relevanten Requirements


class GenerateDocumentsResponse(BaseModel):
    """Response mit generierten Dokumenten"""
    documents: List[GeneratedDocument]
    total_count: int
