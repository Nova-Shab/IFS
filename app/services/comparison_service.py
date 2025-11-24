"""
Service für den Vergleich von IFS-Versionen
"""

from sqlalchemy.orm import Session
from sqlalchemy import and_
from typing import List, Dict
from ..models import Requirement, RequirementChange, StandardVersion
from ..models.requirement import ChangeStatus
from ..schemas.comparison import CompareVersionsResponse, VersionComparisonSummary
from ..schemas.requirement import RequirementChangeRead


class ComparisonService:
    """
    Service-Klasse für den Vergleich von Standard-Versionen
    """

    @staticmethod
    def compare_versions(
        db: Session,
        old_version_id: int,
        new_version_id: int
    ) -> CompareVersionsResponse:
        """
        Vergleicht zwei Versionen eines Standards und gibt die Unterschiede zurück

        Args:
            db: Datenbank-Session
            old_version_id: ID der alten Version
            new_version_id: ID der neuen Version

        Returns:
            CompareVersionsResponse mit allen Änderungen
        """

        # Versionen validieren
        old_version = db.query(StandardVersion).filter(StandardVersion.id == old_version_id).first()
        new_version = db.query(StandardVersion).filter(StandardVersion.id == new_version_id).first()

        if not old_version or not new_version:
            raise ValueError("Eine oder beide Versionen wurden nicht gefunden")

        # Prüfen, ob bereits ein Vergleich existiert
        existing_changes = db.query(RequirementChange).join(
            Requirement,
            RequirementChange.new_requirement_id == Requirement.id
        ).filter(
            Requirement.version_id == new_version_id
        ).all()

        if existing_changes:
            # Verwende existierende Änderungen
            changes = existing_changes
        else:
            # Berechne neue Änderungen
            changes = ComparisonService._calculate_changes(db, old_version_id, new_version_id)

        # Statistiken berechnen
        summary = ComparisonService._calculate_summary(db, old_version_id, new_version_id, changes)

        # Response zusammenstellen
        return CompareVersionsResponse(
            old_version_id=old_version_id,
            new_version_id=new_version_id,
            summary=summary,
            changes=[RequirementChangeRead.model_validate(change) for change in changes]
        )

    @staticmethod
    def _calculate_changes(
        db: Session,
        old_version_id: int,
        new_version_id: int
    ) -> List[RequirementChange]:
        """
        Berechnet die Änderungen zwischen zwei Versionen

        Logik:
        1. Requirements in beiden Versionen → Prüfe auf Änderungen
        2. Requirements nur in neuer Version → NEW
        3. Requirements nur in alter Version → REMOVED
        """

        old_requirements = db.query(Requirement).filter(
            Requirement.version_id == old_version_id
        ).all()

        new_requirements = db.query(Requirement).filter(
            Requirement.version_id == new_version_id
        ).all()

        # Mapping: requirement_id → Requirement
        old_req_map: Dict[str, Requirement] = {
            req.requirement_id.replace("V7", "").replace("V8", ""): req
            for req in old_requirements
        }
        new_req_map: Dict[str, Requirement] = {
            req.requirement_id.replace("V7", "").replace("V8", ""): req
            for req in new_requirements
        }

        changes = []

        # 1. Prüfe Requirements in der neuen Version
        for base_id, new_req in new_req_map.items():
            if base_id in old_req_map:
                old_req = old_req_map[base_id]

                # Prüfe auf Änderungen
                if ComparisonService._has_changed(old_req, new_req):
                    change = RequirementChange(
                        old_requirement_id=old_req.id,
                        new_requirement_id=new_req.id,
                        change_status=ChangeStatus.CHANGED,
                        change_description=ComparisonService._describe_change(old_req, new_req)
                    )
                else:
                    change = RequirementChange(
                        old_requirement_id=old_req.id,
                        new_requirement_id=new_req.id,
                        change_status=ChangeStatus.SAME,
                        change_description="Keine Änderung"
                    )

                changes.append(change)
                db.add(change)
            else:
                # Nur in neuer Version → NEW
                change = RequirementChange(
                    old_requirement_id=None,
                    new_requirement_id=new_req.id,
                    change_status=ChangeStatus.NEW,
                    change_description="Neue Anforderung"
                )
                changes.append(change)
                db.add(change)

        # 2. Prüfe Requirements, die nur in der alten Version existieren → REMOVED
        for base_id, old_req in old_req_map.items():
            if base_id not in new_req_map:
                change = RequirementChange(
                    old_requirement_id=old_req.id,
                    new_requirement_id=None,
                    change_status=ChangeStatus.REMOVED,
                    change_description="Anforderung entfallen"
                )
                changes.append(change)
                db.add(change)

        db.commit()
        return changes

    @staticmethod
    def _has_changed(old_req: Requirement, new_req: Requirement) -> bool:
        """
        Prüft, ob sich ein Requirement geändert hat
        """
        return (
            old_req.title != new_req.title or
            old_req.requirement_summary != new_req.requirement_summary or
            old_req.criticality != new_req.criticality or
            old_req.category != new_req.category
        )

    @staticmethod
    def _describe_change(old_req: Requirement, new_req: Requirement) -> str:
        """
        Beschreibt die Änderung zwischen zwei Requirements
        """
        changes = []

        if old_req.title != new_req.title:
            changes.append("Titel geändert")

        if old_req.requirement_summary != new_req.requirement_summary:
            changes.append("Inhalt geändert")

        if old_req.criticality != new_req.criticality:
            changes.append(f"Kritikalität geändert ({old_req.criticality.value} → {new_req.criticality.value})")

        if old_req.category != new_req.category:
            changes.append("Kategorie geändert")

        return ", ".join(changes)

    @staticmethod
    def _calculate_summary(
        db: Session,
        old_version_id: int,
        new_version_id: int,
        changes: List[RequirementChange]
    ) -> VersionComparisonSummary:
        """
        Berechnet die Zusammenfassung des Vergleichs
        """
        total_old = db.query(Requirement).filter(Requirement.version_id == old_version_id).count()
        total_new = db.query(Requirement).filter(Requirement.version_id == new_version_id).count()

        new_count = sum(1 for c in changes if c.change_status == ChangeStatus.NEW)
        changed_count = sum(1 for c in changes if c.change_status == ChangeStatus.CHANGED)
        removed_count = sum(1 for c in changes if c.change_status == ChangeStatus.REMOVED)
        same_count = sum(1 for c in changes if c.change_status == ChangeStatus.SAME)

        return VersionComparisonSummary(
            new_count=new_count,
            changed_count=changed_count,
            removed_count=removed_count,
            same_count=same_count,
            total_old=total_old,
            total_new=total_new
        )
