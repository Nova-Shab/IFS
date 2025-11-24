"""
API Routes für die IFS-Vergleichsplattform
"""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from ..database import get_db
from ..models import Standard, StandardVersion, Industry, Process, Requirement
from ..schemas import (
    StandardRead, StandardWithVersions, StandardVersionRead,
    IndustryRead, ProcessRead, RequirementRead,
    CompareVersionsRequest, CompareVersionsResponse,
    GenerateDocumentsRequest, GenerateDocumentsResponse
)
from ..services import ComparisonService, DocumentService


router = APIRouter(prefix="/api", tags=["api"])


# ==================== Standards ====================

@router.get("/standards", response_model=List[StandardRead])
def get_standards(db: Session = Depends(get_db)):
    """
    Liefert alle verfügbaren Standards
    """
    standards = db.query(Standard).all()
    return standards


@router.get("/standards/{standard_id}", response_model=StandardWithVersions)
def get_standard(standard_id: int, db: Session = Depends(get_db)):
    """
    Liefert einen Standard mit allen Versionen
    """
    standard = db.query(Standard).filter(Standard.id == standard_id).first()
    if not standard:
        raise HTTPException(status_code=404, detail="Standard nicht gefunden")
    return standard


@router.get("/standards/{standard_id}/versions", response_model=List[StandardVersionRead])
def get_standard_versions(standard_id: int, db: Session = Depends(get_db)):
    """
    Liefert alle Versionen eines Standards
    """
    versions = db.query(StandardVersion).filter(
        StandardVersion.standard_id == standard_id
    ).all()
    return versions


# ==================== Industries ====================

@router.get("/industries", response_model=List[IndustryRead])
def get_industries(db: Session = Depends(get_db)):
    """
    Liefert alle verfügbaren Branchen
    """
    industries = db.query(Industry).all()
    return industries


# ==================== Processes ====================

@router.get("/processes", response_model=List[ProcessRead])
def get_processes(db: Session = Depends(get_db)):
    """
    Liefert alle verfügbaren Prozesse
    """
    processes = db.query(Process).all()
    return processes


# ==================== Requirements ====================

@router.get("/versions/{version_id}/requirements", response_model=List[RequirementRead])
def get_version_requirements(version_id: int, db: Session = Depends(get_db)):
    """
    Liefert alle Anforderungen einer Version
    """
    requirements = db.query(Requirement).filter(
        Requirement.version_id == version_id
    ).all()
    return requirements


# ==================== Comparison ====================

@router.post("/compare", response_model=CompareVersionsResponse)
def compare_versions(request: CompareVersionsRequest, db: Session = Depends(get_db)):
    """
    Vergleicht zwei Versionen eines Standards

    Request Body:
    {
        "old_version_id": 1,
        "new_version_id": 2
    }

    Response:
    {
        "old_version_id": 1,
        "new_version_id": 2,
        "summary": {
            "new_count": 2,
            "changed_count": 3,
            "removed_count": 0,
            "same_count": 5,
            "total_old": 8,
            "total_new": 10
        },
        "changes": [...]
    }
    """
    try:
        result = ComparisonService.compare_versions(
            db=db,
            old_version_id=request.old_version_id,
            new_version_id=request.new_version_id
        )
        return result
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Fehler beim Vergleich: {str(e)}")


# ==================== Document Generation ====================

@router.post("/generate-documents", response_model=GenerateDocumentsResponse)
def generate_documents(request: GenerateDocumentsRequest, db: Session = Depends(get_db)):
    """
    Generiert Dokumenttemplates basierend auf ausgewählten Branchen und Prozessen

    Request Body:
    {
        "standard_id": 1,
        "old_version_id": 1,
        "new_version_id": 2,
        "industry_ids": [1, 2],
        "process_ids": [1, 2, 3]
    }

    Response:
    {
        "documents": [
            {
                "document_type": "sop",
                "title": "SOP – Wareneingangskontrolle",
                "code": "SOP-WE-MEAT-001",
                "content": "# SOP – Wareneingangskontrolle\n\n...",
                "industry_name": "Fleischverarbeitung",
                "process_name": "Wareneingang",
                "has_new_requirements": true,
                "has_changed_requirements": false,
                "relevant_requirements": ["IFS-V8-2.1.1", "IFS-V8-2.1.2"]
            },
            ...
        ],
        "total_count": 5
    }
    """
    try:
        result = DocumentService.generate_documents(
            db=db,
            standard_id=request.standard_id,
            old_version_id=request.old_version_id,
            new_version_id=request.new_version_id,
            industry_ids=request.industry_ids,
            process_ids=request.process_ids
        )
        return result
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Fehler bei der Dokumentgenerierung: {str(e)}")


# ==================== Health Check ====================

@router.get("/health")
def health_check():
    """
    Health Check Endpoint
    """
    return {"status": "ok", "message": "IFS Comparison Platform API is running"}
