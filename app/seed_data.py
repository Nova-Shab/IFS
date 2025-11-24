"""
Seed-Daten für die IFS-Vergleichsplattform

WICHTIG: Alle hier verwendeten Requirement-Texte sind FIKTIV und dienen nur der Demonstration.
Sie basieren NICHT auf den echten IFS-Normen und stellen keine urheberrechtlich geschützten Inhalte dar.
"""

from sqlalchemy.orm import Session
from .models import (
    Standard, StandardVersion, Requirement, RequirementChange,
    Industry, Process, RequirementMapping
)
from .models.requirement import CriticalityLevel, ChangeStatus
from .database import SessionLocal, init_db


def seed_database():
    """
    Füllt die Datenbank mit Beispieldaten
    """
    db = SessionLocal()
    try:
        print("🌱 Starte Seed-Prozess...")

        # 1. Standards erstellen
        print("   → Erstelle Standards...")
        ifs_food = Standard(
            name="IFS Food",
            description="International Featured Standard für Lebensmittelsicherheit",
            organization="IFS Management GmbH"
        )
        db.add(ifs_food)
        db.commit()
        db.refresh(ifs_food)

        # 2. Versionen erstellen
        print("   → Erstelle Standard-Versionen...")
        version_7 = StandardVersion(
            standard_id=ifs_food.id,
            version_number="7",
            release_date="2020-10",
            description="IFS Food Version 7",
            is_current=False
        )
        version_8 = StandardVersion(
            standard_id=ifs_food.id,
            version_number="8",
            release_date="2023-04",
            description="IFS Food Version 8 (aktuelle Version)",
            is_current=True
        )
        db.add_all([version_7, version_8])
        db.commit()
        db.refresh(version_7)
        db.refresh(version_8)

        # 3. Industries erstellen
        print("   → Erstelle Branchen...")
        industries = [
            Industry(name="Fleischverarbeitung", code="MEAT", description="Verarbeitung von Fleisch und Fleischwaren"),
            Industry(name="Getränkeherstellung", code="BEV", description="Herstellung von Getränken inkl. alkoholischer Getränke"),
            Industry(name="Backwaren", code="BAKERY", description="Herstellung von Backwaren und Konditoreiprodukten"),
        ]
        db.add_all(industries)
        db.commit()
        for ind in industries:
            db.refresh(ind)

        # 4. Processes erstellen
        print("   → Erstelle Prozesse...")
        processes = [
            Process(name="Wareneingang", code="WE", category="Logistik", description="Annahme und Kontrolle eingehender Waren"),
            Process(name="Produktion", code="PROD", category="Produktion", description="Herstellungsprozess"),
            Process(name="Zerlegung", code="CUT", category="Produktion", description="Zerlegung und Portionierung"),
            Process(name="Verpackung", code="PACK", category="Produktion", description="Verpackung der Endprodukte"),
            Process(name="Reinigung", code="CLEAN", category="Support", description="Reinigung und Desinfektion"),
            Process(name="Wartung", code="MAINT", category="Support", description="Instandhaltung von Anlagen"),
        ]
        db.add_all(processes)
        db.commit()
        for proc in processes:
            db.refresh(proc)

        # 5. Requirements für Version 7 erstellen
        print("   → Erstelle Requirements für Version 7...")
        v7_requirements = [
            Requirement(
                version_id=version_7.id,
                requirement_id="IFS-V7-1.1.1",
                chapter="1.1",
                title="Verantwortung der Geschäftsleitung",
                category="Managementsystem",
                requirement_summary="Die Geschäftsleitung muss die Verantwortung für Lebensmittelsicherheit übernehmen und dokumentieren.",
                risk_area="Management",
                criticality=CriticalityLevel.HIGH
            ),
            Requirement(
                version_id=version_7.id,
                requirement_id="IFS-V7-2.1.1",
                chapter="2.1",
                title="Temperaturkontrolle Wareneingang",
                category="Wareneingangskontrolle",
                requirement_summary="Bei Anlieferung temperaturgeführter Waren muss die Temperatur gemessen und dokumentiert werden.",
                risk_area="Hygiene",
                criticality=CriticalityLevel.HIGH
            ),
            Requirement(
                version_id=version_7.id,
                requirement_id="IFS-V7-2.1.2",
                chapter="2.1",
                title="Lieferantenbewertung",
                category="Wareneingangskontrolle",
                requirement_summary="Lieferanten müssen regelmäßig bewertet und freigegeben werden.",
                risk_area="Qualitätssicherung",
                criticality=CriticalityLevel.MEDIUM
            ),
            Requirement(
                version_id=version_7.id,
                requirement_id="IFS-V7-3.1.1",
                chapter="3.1",
                title="Produktionshygiene",
                category="Produktion",
                requirement_summary="Die Produktionsumgebung muss hygienisch einwandfrei sein und regelmäßig gereinigt werden.",
                risk_area="Hygiene",
                criticality=CriticalityLevel.CRITICAL
            ),
            Requirement(
                version_id=version_7.id,
                requirement_id="IFS-V7-4.1.1",
                chapter="4.1",
                title="Reinigungsplan",
                category="Reinigung",
                requirement_summary="Ein dokumentierter Reinigungsplan mit Frequenzen und Verantwortlichkeiten muss vorhanden sein.",
                risk_area="Hygiene",
                criticality=CriticalityLevel.HIGH
            ),
        ]
        db.add_all(v7_requirements)
        db.commit()
        for req in v7_requirements:
            db.refresh(req)

        # 6. Requirements für Version 8 erstellen (mit Änderungen)
        print("   → Erstelle Requirements für Version 8...")
        v8_requirements = [
            # SAME - unverändert übernommen
            Requirement(
                version_id=version_8.id,
                requirement_id="IFS-V8-1.1.1",
                chapter="1.1",
                title="Verantwortung der Geschäftsleitung",
                category="Managementsystem",
                requirement_summary="Die Geschäftsleitung muss die Verantwortung für Lebensmittelsicherheit übernehmen und dokumentieren.",
                risk_area="Management",
                criticality=CriticalityLevel.HIGH
            ),
            # CHANGED - Temperaturkontrolle erweitert
            Requirement(
                version_id=version_8.id,
                requirement_id="IFS-V8-2.1.1",
                chapter="2.1",
                title="Temperaturkontrolle und Rückverfolgbarkeit Wareneingang",
                category="Wareneingangskontrolle",
                requirement_summary="Bei Anlieferung temperaturgeführter Waren muss die Temperatur gemessen, dokumentiert und rückverfolgbar sein. Zusätzlich muss die Kühlkette lückenlos nachgewiesen werden.",
                risk_area="Hygiene",
                criticality=CriticalityLevel.CRITICAL  # erhöht von HIGH
            ),
            # SAME - Lieferantenbewertung unverändert
            Requirement(
                version_id=version_8.id,
                requirement_id="IFS-V8-2.1.2",
                chapter="2.1",
                title="Lieferantenbewertung",
                category="Wareneingangskontrolle",
                requirement_summary="Lieferanten müssen regelmäßig bewertet und freigegeben werden.",
                risk_area="Qualitätssicherung",
                criticality=CriticalityLevel.MEDIUM
            ),
            # SAME - Produktionshygiene unverändert
            Requirement(
                version_id=version_8.id,
                requirement_id="IFS-V8-3.1.1",
                chapter="3.1",
                title="Produktionshygiene",
                category="Produktion",
                requirement_summary="Die Produktionsumgebung muss hygienisch einwandfrei sein und regelmäßig gereinigt werden.",
                risk_area="Hygiene",
                criticality=CriticalityLevel.CRITICAL
            ),
            # CHANGED - Reinigungsplan erweitert
            Requirement(
                version_id=version_8.id,
                requirement_id="IFS-V8-4.1.1",
                chapter="4.1",
                title="Reinigungsplan und Validierung",
                category="Reinigung",
                requirement_summary="Ein dokumentierter Reinigungsplan mit Frequenzen und Verantwortlichkeiten muss vorhanden sein. Zusätzlich muss die Wirksamkeit der Reinigung validiert werden.",
                risk_area="Hygiene",
                criticality=CriticalityLevel.HIGH
            ),
            # NEW - Neue Anforderung in V8
            Requirement(
                version_id=version_8.id,
                requirement_id="IFS-V8-5.1.1",
                chapter="5.1",
                title="Allergenkontrolle",
                category="Produktsicherheit",
                requirement_summary="Es muss ein dokumentiertes Allergenmanagement vorhanden sein, das Kontaminationen verhindert.",
                risk_area="Allergen Control",
                criticality=CriticalityLevel.CRITICAL
            ),
            # NEW - Weitere neue Anforderung
            Requirement(
                version_id=version_8.id,
                requirement_id="IFS-V8-6.1.1",
                chapter="6.1",
                title="Wartungsplanung",
                category="Instandhaltung",
                requirement_summary="Alle produktionsrelevanten Anlagen müssen in einem Wartungsplan erfasst sein mit definierten Wartungsintervallen.",
                risk_area="Technische Sicherheit",
                criticality=CriticalityLevel.MEDIUM
            ),
        ]
        db.add_all(v8_requirements)
        db.commit()
        for req in v8_requirements:
            db.refresh(req)

        # 7. RequirementChanges erstellen
        print("   → Erstelle Requirement-Changes...")
        changes = [
            # SAME
            RequirementChange(
                old_requirement_id=v7_requirements[0].id,
                new_requirement_id=v8_requirements[0].id,
                change_status=ChangeStatus.SAME,
                change_description="Keine Änderung"
            ),
            # CHANGED - Temperaturkontrolle
            RequirementChange(
                old_requirement_id=v7_requirements[1].id,
                new_requirement_id=v8_requirements[1].id,
                change_status=ChangeStatus.CHANGED,
                change_description="Erweitert um Rückverfolgbarkeit und lückenlose Kühlketten-Dokumentation. Kritikalität erhöht."
            ),
            # SAME
            RequirementChange(
                old_requirement_id=v7_requirements[2].id,
                new_requirement_id=v8_requirements[2].id,
                change_status=ChangeStatus.SAME,
                change_description="Keine Änderung"
            ),
            # SAME
            RequirementChange(
                old_requirement_id=v7_requirements[3].id,
                new_requirement_id=v8_requirements[3].id,
                change_status=ChangeStatus.SAME,
                change_description="Keine Änderung"
            ),
            # CHANGED - Reinigungsplan
            RequirementChange(
                old_requirement_id=v7_requirements[4].id,
                new_requirement_id=v8_requirements[4].id,
                change_status=ChangeStatus.CHANGED,
                change_description="Erweitert um Validierung der Reinigungswirksamkeit"
            ),
            # NEW - Allergenkontrolle
            RequirementChange(
                old_requirement_id=None,
                new_requirement_id=v8_requirements[5].id,
                change_status=ChangeStatus.NEW,
                change_description="Neue Anforderung in Version 8"
            ),
            # NEW - Wartungsplanung
            RequirementChange(
                old_requirement_id=None,
                new_requirement_id=v8_requirements[6].id,
                change_status=ChangeStatus.NEW,
                change_description="Neue Anforderung in Version 8"
            ),
        ]
        db.add_all(changes)
        db.commit()

        # 8. RequirementMappings erstellen
        print("   → Erstelle Requirement-Mappings...")
        # Mapping-Logik: Welche Requirements sind für welche Branchen und Prozesse relevant?

        # Fleischverarbeitung
        meat_industry = next(i for i in industries if i.code == "MEAT")
        wareneingang = next(p for p in processes if p.code == "WE")
        produktion = next(p for p in processes if p.code == "PROD")
        zerlegung = next(p for p in processes if p.code == "CUT")
        verpackung = next(p for p in processes if p.code == "PACK")
        reinigung = next(p for p in processes if p.code == "CLEAN")
        wartung = next(p for p in processes if p.code == "MAINT")

        mappings = []

        # V8 Mappings (für aktuelle Version)
        # Temperaturkontrolle → Fleisch + Wareneingang
        mappings.append(RequirementMapping(
            requirement_id=v8_requirements[1].id,
            industry_id=meat_industry.id,
            process_id=wareneingang.id
        ))

        # Produktionshygiene → Fleisch + Produktion + Zerlegung
        mappings.append(RequirementMapping(
            requirement_id=v8_requirements[3].id,
            industry_id=meat_industry.id,
            process_id=produktion.id
        ))
        mappings.append(RequirementMapping(
            requirement_id=v8_requirements[3].id,
            industry_id=meat_industry.id,
            process_id=zerlegung.id
        ))

        # Reinigungsplan → Fleisch + Reinigung
        mappings.append(RequirementMapping(
            requirement_id=v8_requirements[4].id,
            industry_id=meat_industry.id,
            process_id=reinigung.id
        ))

        # Allergenkontrolle → Fleisch + Produktion + Verpackung
        mappings.append(RequirementMapping(
            requirement_id=v8_requirements[5].id,
            industry_id=meat_industry.id,
            process_id=produktion.id
        ))
        mappings.append(RequirementMapping(
            requirement_id=v8_requirements[5].id,
            industry_id=meat_industry.id,
            process_id=verpackung.id
        ))

        # Wartungsplanung → Fleisch + Wartung
        mappings.append(RequirementMapping(
            requirement_id=v8_requirements[6].id,
            industry_id=meat_industry.id,
            process_id=wartung.id
        ))

        db.add_all(mappings)
        db.commit()

        print("✅ Seed-Daten erfolgreich erstellt!")
        print(f"   • {len(industries)} Branchen")
        print(f"   • {len(processes)} Prozesse")
        print(f"   • {len(v7_requirements)} Requirements (Version 7)")
        print(f"   • {len(v8_requirements)} Requirements (Version 8)")
        print(f"   • {len(changes)} Requirement-Changes")
        print(f"   • {len(mappings)} Requirement-Mappings")

    except Exception as e:
        print(f"❌ Fehler beim Seeding: {e}")
        db.rollback()
        raise
    finally:
        db.close()


if __name__ == "__main__":
    init_db()
    seed_database()
