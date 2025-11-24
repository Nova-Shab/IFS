"""
Service für die automatische Generierung von Dokumenttemplates
"""

from sqlalchemy.orm import Session
from typing import List, Dict
from ..models import (
    Requirement, RequirementMapping, Industry, Process,
    RequirementChange, StandardVersion
)
from ..models.requirement import ChangeStatus
from ..models.document import DocumentType
from ..schemas.document import GenerateDocumentsResponse, GeneratedDocument


class DocumentService:
    """
    Service-Klasse für die Generierung von Dokumenttemplates
    """

    # Mapping: Welche Dokumenttypen werden für welche Prozesse benötigt?
    PROCESS_DOCUMENT_MAPPING = {
        "WE": [  # Wareneingang
            ("sop", "SOP – Wareneingangskontrolle"),
            ("form", "Formblatt – Wareneingangskontrolle"),
            ("checklist", "Checkliste – Wareneingang Temperaturkontrolle"),
        ],
        "PROD": [  # Produktion
            ("sop", "SOP – Produktionshygiene"),
            ("work_instruction", "Arbeitsanweisung – Hygienemaßnahmen"),
            ("checklist", "Checkliste – Produktionshygiene"),
        ],
        "CUT": [  # Zerlegung
            ("sop", "SOP – Zerlegung und Portionierung"),
            ("work_instruction", "Arbeitsanweisung – Hygiene bei Zerlegung"),
            ("checklist", "Checkliste – Zerlegungshygiene"),
        ],
        "PACK": [  # Verpackung
            ("sop", "SOP – Verpackungsprozess"),
            ("form", "Formblatt – Allergenkennzeichnung"),
            ("checklist", "Checkliste – Verpackungskontrolle"),
        ],
        "CLEAN": [  # Reinigung
            ("sop", "SOP – Reinigung und Desinfektion"),
            ("form", "Formblatt – Reinigungsplan"),
            ("checklist", "Checkliste – Reinigungskontrolle"),
        ],
        "MAINT": [  # Wartung
            ("sop", "SOP – Wartung und Instandhaltung"),
            ("form", "Formblatt – Wartungsplan"),
            ("record", "Aufzeichnung – Wartungsdurchführung"),
        ],
    }

    @staticmethod
    def generate_documents(
        db: Session,
        standard_id: int,
        old_version_id: int,
        new_version_id: int,
        industry_ids: List[int],
        process_ids: List[int]
    ) -> GenerateDocumentsResponse:
        """
        Generiert Dokumenttemplates basierend auf ausgewählten Branchen und Prozessen

        Args:
            db: Datenbank-Session
            standard_id: ID des Standards
            old_version_id: ID der alten Version
            new_version_id: ID der neuen Version
            industry_ids: Liste der ausgewählten Branchen
            process_ids: Liste der ausgewählten Prozesse

        Returns:
            GenerateDocumentsResponse mit generierten Dokumenten
        """

        # Lade Branchen und Prozesse
        industries = db.query(Industry).filter(Industry.id.in_(industry_ids)).all()
        processes = db.query(Process).filter(Process.id.in_(process_ids)).all()

        generated_documents = []

        # Für jede Kombination aus Branche und Prozess
        for industry in industries:
            for process in processes:
                # Finde relevante Requirements
                mappings = db.query(RequirementMapping).filter(
                    RequirementMapping.industry_id == industry.id,
                    RequirementMapping.process_id == process.id
                ).all()

                if not mappings:
                    continue

                requirement_ids = [m.requirement_id for m in mappings]
                requirements = db.query(Requirement).filter(
                    Requirement.id.in_(requirement_ids)
                ).all()

                # Prüfe, ob neue oder geänderte Requirements dabei sind
                changes = db.query(RequirementChange).filter(
                    RequirementChange.new_requirement_id.in_(requirement_ids)
                ).all()

                has_new = any(c.change_status == ChangeStatus.NEW for c in changes)
                has_changed = any(c.change_status == ChangeStatus.CHANGED for c in changes)

                # Generiere Dokumente für diesen Prozess
                if process.code in DocumentService.PROCESS_DOCUMENT_MAPPING:
                    doc_templates = DocumentService.PROCESS_DOCUMENT_MAPPING[process.code]

                    for doc_type, doc_title in doc_templates:
                        # Generiere Template-Content
                        content = DocumentService._generate_template_content(
                            doc_type=doc_type,
                            title=doc_title,
                            industry=industry,
                            process=process,
                            requirements=requirements,
                            has_new=has_new,
                            has_changed=has_changed
                        )

                        # Code generieren
                        code = DocumentService._generate_document_code(
                            doc_type=doc_type,
                            process_code=process.code,
                            industry_code=industry.code
                        )

                        generated_doc = GeneratedDocument(
                            document_type=doc_type,
                            title=doc_title,
                            code=code,
                            content=content,
                            industry_name=industry.name,
                            process_name=process.name,
                            has_new_requirements=has_new,
                            has_changed_requirements=has_changed,
                            relevant_requirements=[req.requirement_id for req in requirements]
                        )

                        generated_documents.append(generated_doc)

        return GenerateDocumentsResponse(
            documents=generated_documents,
            total_count=len(generated_documents)
        )

    @staticmethod
    def _generate_document_code(doc_type: str, process_code: str, industry_code: str) -> str:
        """
        Generiert einen Dokumenten-Code

        Beispiel: SOP-WE-MEAT-001
        """
        doc_prefix = {
            "sop": "SOP",
            "form": "FB",
            "checklist": "CL",
            "work_instruction": "AWI",
            "record": "REC",
            "policy": "POL"
        }.get(doc_type, "DOC")

        return f"{doc_prefix}-{process_code}-{industry_code}-001"

    @staticmethod
    def _generate_template_content(
        doc_type: str,
        title: str,
        industry: Industry,
        process: Process,
        requirements: List[Requirement],
        has_new: bool,
        has_changed: bool
    ) -> str:
        """
        Generiert den Inhalt eines Dokument-Templates als Markdown

        WICHTIG: Dies ist ein generiertes Template, kein Originaltext!
        """

        # Change-Hinweis
        change_notice = ""
        if has_new or has_changed:
            change_notice = "\n> **⚠️ HINWEIS:** Dieses Dokument ist von neuen oder geänderten Anforderungen betroffen.\n"
            if has_new:
                change_notice += "> - Es gibt neue Anforderungen, die berücksichtigt werden müssen.\n"
            if has_changed:
                change_notice += "> - Bestehende Anforderungen wurden geändert.\n"

        # Template je nach Dokumenttyp
        if doc_type == "sop":
            return DocumentService._generate_sop_template(
                title, industry, process, requirements, change_notice
            )
        elif doc_type == "form":
            return DocumentService._generate_form_template(
                title, industry, process, requirements, change_notice
            )
        elif doc_type == "checklist":
            return DocumentService._generate_checklist_template(
                title, industry, process, requirements, change_notice
            )
        elif doc_type == "work_instruction":
            return DocumentService._generate_work_instruction_template(
                title, industry, process, requirements, change_notice
            )
        elif doc_type == "record":
            return DocumentService._generate_record_template(
                title, industry, process, requirements, change_notice
            )
        else:
            return f"# {title}\n\n(Template für {doc_type} wird noch implementiert)"

    @staticmethod
    def _generate_sop_template(
        title: str,
        industry: Industry,
        process: Process,
        requirements: List[Requirement],
        change_notice: str
    ) -> str:
        """Generiert eine SOP-Vorlage"""

        req_list = "\n".join([
            f"- **{req.requirement_id}**: {req.title} (Kritikalität: {req.criticality.value})"
            for req in requirements
        ])

        return f"""# {title}

{change_notice}

## 1. Zweck und Geltungsbereich

**Zweck:**
Diese Verfahrensanweisung beschreibt die Vorgehensweise für {process.name} im Bereich {industry.name}.

**Geltungsbereich:**
- Branche: {industry.name}
- Prozess: {process.name}
- Standort: [Standort einfügen]

## 2. Verantwortlichkeiten

| Rolle | Verantwortung |
|-------|---------------|
| Prozessverantwortlicher | Umsetzung und Überwachung |
| QM-Beauftragter | Überwachung der Einhaltung |
| Geschäftsführung | Freigabe und Ressourcenbereitstellung |

## 3. Relevante Anforderungen

Dieses Dokument adressiert folgende Anforderungen:

{req_list}

## 4. Verfahrensbeschreibung

### 4.1 Vorbereitung
1. [Schritt beschreiben]
2. [Schritt beschreiben]
3. [Schritt beschreiben]

### 4.2 Durchführung
1. [Schritt beschreiben]
2. [Schritt beschreiben]
3. [Schritt beschreiben]

### 4.3 Kontrolle und Dokumentation
1. [Schritt beschreiben]
2. [Schritt beschreiben]

### 4.4 Abweichungsmanagement
Bei Abweichungen:
- [Maßnahme beschreiben]
- Dokumentation auf [Formblatt XY]

## 5. Aufzeichnungen

| Dokument | Aufbewahrungsfrist |
|----------|-------------------|
| [Formblatt 1] | [Frist] |
| [Formblatt 2] | [Frist] |

## 6. Mitgeltende Unterlagen

- [Dokument 1]
- [Dokument 2]

## 7. Änderungshistorie

| Version | Datum | Änderung | Bearbeiter |
|---------|-------|----------|-----------|
| 1.0 | [Datum] | Erstellung | [Name] |

---
**Freigabe:**
- Erstellt: ________________ (Datum/Unterschrift)
- Geprüft: ________________ (Datum/Unterschrift)
- Genehmigt: ______________ (Datum/Unterschrift)
"""

    @staticmethod
    def _generate_form_template(
        title: str,
        industry: Industry,
        process: Process,
        requirements: List[Requirement],
        change_notice: str
    ) -> str:
        """Generiert ein Formblatt-Template"""

        return f"""# {title}

{change_notice}

**Branche:** {industry.name}
**Prozess:** {process.name}
**Dokumentennummer:** [FB-XXX]
**Version:** 1.0

---

## Allgemeine Informationen

| Feld | Wert |
|------|------|
| Datum | ________________ |
| Uhrzeit | ________________ |
| Bearbeiter | ________________ |
| Abteilung | ________________ |

## Erfasste Daten

| Parameter | Sollwert | Istwert | i.O. | Bemerkung |
|-----------|----------|---------|------|-----------|
| [Parameter 1] | [Wert] | _______ | ☐ | _________ |
| [Parameter 2] | [Wert] | _______ | ☐ | _________ |
| [Parameter 3] | [Wert] | _______ | ☐ | _________ |

## Maßnahmen bei Abweichungen

| Abweichung | Maßnahme | Verantwortlich | Termin | erledigt |
|------------|----------|----------------|--------|----------|
| ___________ | ________ | ______________ | ______ | ☐ |

## Unterschrift

___________________________________
(Datum/Unterschrift Durchführender)

___________________________________
(Datum/Unterschrift Kontrolle)

---
**Relevante Anforderungen:**
{", ".join([req.requirement_id for req in requirements])}
"""

    @staticmethod
    def _generate_checklist_template(
        title: str,
        industry: Industry,
        process: Process,
        requirements: List[Requirement],
        change_notice: str
    ) -> str:
        """Generiert eine Checklisten-Vorlage"""

        return f"""# {title}

{change_notice}

**Branche:** {industry.name}
**Prozess:** {process.name}
**Dokumentennummer:** [CL-XXX]

---

| Datum: ____________ | Bearbeiter: _________________ | Abteilung: ____________ |

## Prüfpunkte

| Nr. | Prüfpunkt | i.O. | n.i.O. | Bemerkung |
|-----|-----------|------|--------|-----------|
| 1. | [Prüfpunkt beschreiben] | ☐ | ☐ | _________ |
| 2. | [Prüfpunkt beschreiben] | ☐ | ☐ | _________ |
| 3. | [Prüfpunkt beschreiben] | ☐ | ☐ | _________ |
| 4. | [Prüfpunkt beschreiben] | ☐ | ☐ | _________ |
| 5. | [Prüfpunkt beschreiben] | ☐ | ☐ | _________ |

## Bewertung

**Ergebnis:**
- ☐ Alle Prüfpunkte erfüllt
- ☐ Abweichungen festgestellt (siehe Bemerkungen)

**Maßnahmen:**
___________________________________________________________________
___________________________________________________________________

**Unterschrift:**
___________________________________
(Datum/Unterschrift)

---
**Relevante Anforderungen:**
{", ".join([req.requirement_id for req in requirements])}
"""

    @staticmethod
    def _generate_work_instruction_template(
        title: str,
        industry: Industry,
        process: Process,
        requirements: List[Requirement],
        change_notice: str
    ) -> str:
        """Generiert eine Arbeitsanweisung"""

        return f"""# {title}

{change_notice}

**Branche:** {industry.name}
**Prozess:** {process.name}

---

## Zielsetzung

Diese Arbeitsanweisung beschreibt die konkrete Durchführung von [Tätigkeit] für {process.name}.

## Benötigte Materialien/Ausrüstung

- [Material 1]
- [Material 2]
- [Material 3]

## Arbeitsschritte

### Schritt 1: [Titel]
**Was:** [Beschreibung]
**Wie:** [Detaillierte Anleitung]
**Worauf achten:** [Wichtige Hinweise]

### Schritt 2: [Titel]
**Was:** [Beschreibung]
**Wie:** [Detaillierte Anleitung]
**Worauf achten:** [Wichtige Hinweise]

### Schritt 3: [Titel]
**Was:** [Beschreibung]
**Wie:** [Detaillierte Anleitung]
**Worauf achten:** [Wichtige Hinweise]

## Sicherheitshinweise

⚠️ **Wichtig:**
- [Sicherheitshinweis 1]
- [Sicherheitshinweis 2]

## Dokumentation

Folgende Aufzeichnungen sind zu führen:
- [Aufzeichnung 1]
- [Aufzeichnung 2]

---
**Relevante Anforderungen:**
{", ".join([req.requirement_id for req in requirements])}
"""

    @staticmethod
    def _generate_record_template(
        title: str,
        industry: Industry,
        process: Process,
        requirements: List[Requirement],
        change_notice: str
    ) -> str:
        """Generiert eine Aufzeichnungsvorlage"""

        return f"""# {title}

{change_notice}

**Branche:** {industry.name}
**Prozess:** {process.name}

---

## Aufzeichnungsdaten

| Datum | Uhrzeit | Durchgeführt von | Aktivität | Ergebnis | Bemerkung |
|-------|---------|------------------|-----------|----------|-----------|
| ______ | ______ | _______________ | _________ | ________ | _________ |
| ______ | ______ | _______________ | _________ | ________ | _________ |
| ______ | ______ | _______________ | _________ | ________ | _________ |
| ______ | ______ | _______________ | _________ | ________ | _________ |
| ______ | ______ | _______________ | _________ | ________ | _________ |

## Monatliche Auswertung

**Zeitraum:** ____________
**Anzahl Durchführungen:** ____________
**Anzahl Abweichungen:** ____________

**Trend:**
- ☐ Stabil
- ☐ Verbesserung
- ☐ Verschlechterung

**Maßnahmen:**
___________________________________________________________________

---
**Relevante Anforderungen:**
{", ".join([req.requirement_id for req in requirements])}
"""
