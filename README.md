# 🔍 IFS Comparison Platform

Eine Webplattform zum Vergleich von IFS-Versionen und zur automatischen Generierung von Dokumenten und Formblättern für die Lebensmittelindustrie.

## 📋 Inhaltsverzeichnis

- [Überblick](#überblick)
- [Features](#features)
- [Technologie-Stack](#technologie-stack)
- [Installation](#installation)
- [Nutzung](#nutzung)
- [Projektstruktur](#projektstruktur)
- [API-Dokumentation](#api-dokumentation)
- [Datenmodell](#datenmodell)
- [Erweiterung](#erweiterung)
- [Wichtige Hinweise](#wichtige-hinweise)

---

## 🎯 Überblick

Die **IFS Comparison Platform** ermöglicht es QM-Beauftragten in der Lebensmittelindustrie:

1. **Versionen vergleichen**: Automatischer Vergleich zwischen verschiedenen IFS-Versionen (z.B. IFS Food v7 vs. v8)
2. **Änderungen identifizieren**: Erkennung von neuen, geänderten oder entfallenen Anforderungen
3. **Dokumente generieren**: Automatische Erstellung von Templates für:
   - Verfahrensanweisungen (SOPs)
   - Formblätter
   - Checklisten
   - Arbeitsanweisungen
   - Aufzeichnungen

4. **Branchenspezifisch**: Anpassung an verschiedene Branchen (Fleisch, Getränke, Backwaren, etc.)
5. **Prozessorientiert**: Fokus auf spezifische Prozesse (Wareneingang, Produktion, Reinigung, etc.)

**WICHTIG**: Alle Requirements in dieser Plattform sind **fiktive Beispieldaten** und stellen keine urheberrechtlich geschützten IFS-Originaltexte dar.

---

## ✨ Features

### ✅ Implementiert

- **Versionsvergleich**: Automatischer Vergleich von Standard-Versionen mit Änderungshistorie
- **Datenmodell**: Vollständiges ORM-Modell mit SQLAlchemy 2.0
- **REST API**: FastAPI mit automatischer OpenAPI-Dokumentation
- **Dokumentgenerierung**: Template-Engine für verschiedene Dokumenttypen
- **Web-Interface**: Modernes, responsives Frontend
- **Seed-Daten**: Beispieldaten für IFS Food v7 und v8

### 🚀 Geplante Erweiterungen

- Export als PDF/Word
- Mehrsprachigkeit
- n8n-Integration für Workflows
- Benutzerverwaltung & Rechtesystem
- Import echter IFS-Daten (strukturiert)
- Versionierung der generierten Dokumente

---

## 🛠 Technologie-Stack

### Backend
- **Python 3.10+**
- **FastAPI** - Modernes Web-Framework
- **SQLAlchemy 2.0** - ORM
- **Pydantic v2** - Datenvalidierung
- **Uvicorn** - ASGI Server

### Frontend
- **Vanilla JavaScript** - Kein Framework-Overhead
- **HTML5/CSS3** - Modernes, responsives Design

### Datenbank
- **SQLite** - Für Prototyp (einfach auf PostgreSQL/MySQL umstellbar)

---

## 📦 Installation

### Voraussetzungen

- Python 3.10 oder höher
- pip (Python Package Manager)

### Schritt 1: Repository klonen

```bash
cd /path/to/your/projects
git clone <repository-url>
cd IFS
```

### Schritt 2: Virtuelle Umgebung erstellen (empfohlen)

```bash
python -m venv venv

# Aktivieren (Linux/Mac):
source venv/bin/activate

# Aktivieren (Windows):
venv\Scripts\activate
```

### Schritt 3: Dependencies installieren

```bash
pip install -r requirements.txt
```

### Schritt 4: Datenbank initialisieren und Seed-Daten laden

```bash
python run.py --seed
```

Dies erstellt:
- Die SQLite-Datenbank `ifs_platform.db`
- Beispieldaten für IFS Food v7 und v8
- 3 Branchen (Fleischverarbeitung, Getränke, Backwaren)
- 6 Prozesse (Wareneingang, Produktion, Zerlegung, Verpackung, Reinigung, Wartung)
- Mehrere Beispiel-Requirements mit Änderungshistorie

---

## 🚀 Nutzung

### Server starten

```bash
python run.py
```

Die Anwendung ist dann erreichbar unter:
- **Web-Interface**: http://localhost:8000
- **API-Dokumentation**: http://localhost:8000/api/docs
- **Alternative API-Docs**: http://localhost:8000/api/redoc

### Typischer Workflow

#### 1️⃣ **Versionen vergleichen**

1. Öffne http://localhost:8000
2. Wähle einen Standard (z.B. "IFS Food")
3. Wähle zwei Versionen zum Vergleich (z.B. v7 und v8)
4. Klicke auf "Versionen vergleichen"
5. Erhalte eine Übersicht über:
   - Neue Anforderungen
   - Geänderte Anforderungen
   - Entfallene Anforderungen
   - Unveränderte Anforderungen

#### 2️⃣ **Branche und Prozesse wählen**

1. Wähle relevante Branchen (z.B. "Fleischverarbeitung")
2. Wähle relevante Prozesse (z.B. "Wareneingang", "Produktion", "Reinigung")

#### 3️⃣ **Dokumente generieren**

1. Klicke auf "Dokumente generieren"
2. Das System erstellt automatisch Templates für:
   - SOPs (Standard Operating Procedures)
   - Formblätter
   - Checklisten
   - Arbeitsanweisungen
3. Jedes Dokument enthält:
   - Strukturierten Inhalt
   - Relevante Anforderungen
   - Hinweise auf neue/geänderte Requirements

### API-Nutzung (Programmatisch)

#### Beispiel: Versionen vergleichen

```bash
curl -X POST "http://localhost:8000/api/compare" \
  -H "Content-Type: application/json" \
  -d '{
    "old_version_id": 1,
    "new_version_id": 2
  }'
```

#### Beispiel: Dokumente generieren

```bash
curl -X POST "http://localhost:8000/api/generate-documents" \
  -H "Content-Type: application/json" \
  -d '{
    "standard_id": 1,
    "old_version_id": 1,
    "new_version_id": 2,
    "industry_ids": [1],
    "process_ids": [1, 2, 5]
  }'
```

### Weitere Kommandos

```bash
# Datenbank zurücksetzen
python run.py --reset-db

# Hilfe anzeigen
python run.py --help
```

---

## 📁 Projektstruktur

```
IFS/
├── app/                          # Hauptanwendung
│   ├── __init__.py
│   ├── main.py                   # FastAPI App
│   ├── database.py               # Datenbank-Konfiguration
│   ├── seed_data.py              # Beispieldaten
│   │
│   ├── models/                   # SQLAlchemy Modelle
│   │   ├── __init__.py
│   │   ├── base.py              # Basis-Klassen
│   │   ├── standard.py          # Standard & StandardVersion
│   │   ├── requirement.py       # Requirement & RequirementChange
│   │   ├── industry.py          # Industry
│   │   ├── process.py           # Process
│   │   ├── mapping.py           # RequirementMapping
│   │   └── document.py          # DocumentTemplate
│   │
│   ├── schemas/                  # Pydantic Schemas
│   │   ├── __init__.py
│   │   ├── standard.py
│   │   ├── requirement.py
│   │   ├── industry.py
│   │   ├── process.py
│   │   ├── document.py
│   │   └── comparison.py
│   │
│   ├── services/                 # Business Logic
│   │   ├── __init__.py
│   │   ├── comparison_service.py  # Versionsvergleich
│   │   └── document_service.py    # Dokumentgenerierung
│   │
│   └── api/                      # API Routes
│       ├── __init__.py
│       └── routes.py             # Alle API-Endpoints
│
├── templates/                    # HTML Templates
│   └── index.html               # Haupt-Frontend
│
├── static/                       # Statische Dateien (leer)
│
├── requirements.txt              # Python Dependencies
├── run.py                       # Start-Script
├── README.md                    # Diese Datei
└── ifs_platform.db              # SQLite Datenbank (nach Init)
```

---

## 🌐 API-Dokumentation

### Endpoints

| Methode | Endpoint | Beschreibung |
|---------|----------|--------------|
| `GET` | `/api/standards` | Liste aller Standards |
| `GET` | `/api/standards/{id}` | Standard mit Versionen |
| `GET` | `/api/standards/{id}/versions` | Versionen eines Standards |
| `GET` | `/api/industries` | Liste aller Branchen |
| `GET` | `/api/processes` | Liste aller Prozesse |
| `GET` | `/api/versions/{id}/requirements` | Requirements einer Version |
| `POST` | `/api/compare` | Versionen vergleichen |
| `POST` | `/api/generate-documents` | Dokumente generieren |
| `GET` | `/api/health` | Health Check |

Vollständige API-Dokumentation: http://localhost:8000/api/docs

---

## 🗄 Datenmodell

### Entitäten

```
Standard
  └── StandardVersion
        └── Requirement
              ├── RequirementChange (Änderungshistorie)
              └── RequirementMapping
                    ├── Industry
                    └── Process

DocumentTemplate (generiert)
  └── TemplateRequirement (Verknüpfungen)
```

### Wichtige Enums

- **CriticalityLevel**: `low`, `medium`, `high`, `critical`
- **ChangeStatus**: `new`, `changed`, `removed`, `same`
- **DocumentType**: `sop`, `form`, `checklist`, `work_instruction`, `record`, `policy`

---

## 🔧 Erweiterung

### Eigene Daten hinzufügen

#### 1. Neue Branche hinzufügen

Bearbeite `app/seed_data.py`:

```python
industries = [
    # ... bestehende ...
    Industry(
        name="Deine neue Branche",
        code="CODE",
        description="Beschreibung"
    ),
]
```

#### 2. Neuen Prozess hinzufügen

```python
processes = [
    # ... bestehende ...
    Process(
        name="Dein neuer Prozess",
        code="CODE",
        category="Kategorie",
        description="Beschreibung"
    ),
]
```

#### 3. Neue Requirements hinzufügen

```python
Requirement(
    version_id=version_8.id,
    requirement_id="IFS-V8-X.X.X",
    chapter="X.X",
    title="Titel der Anforderung",
    category="Kategorie",
    requirement_summary="Zusammenfassung (KEIN Originaltext!)",
    risk_area="Risikobereich",
    criticality=CriticalityLevel.HIGH
)
```

#### 4. Mappings erstellen

```python
RequirementMapping(
    requirement_id=requirement.id,
    industry_id=industry.id,
    process_id=process.id
)
```

Danach:

```bash
python run.py --reset-db
```

### Dokumenttemplates anpassen

Bearbeite `app/services/document_service.py`:

- `PROCESS_DOCUMENT_MAPPING`: Welche Dokumente für welche Prozesse?
- `_generate_*_template()`: Template-Generierung anpassen

### Datenbank wechseln (zu PostgreSQL)

Ändere `app/database.py`:

```python
DATABASE_URL = "postgresql://user:password@localhost/ifs_platform"
```

Installiere:

```bash
pip install psycopg2-binary
```

---

## ⚠️ Wichtige Hinweise

### Copyright & Urheberrecht

**WICHTIG**: Diese Plattform enthält **KEINE** urheberrechtlich geschützten IFS-Originaltexte!

- Alle Requirements sind **fiktive Beispieldaten**
- Die Struktur bildet das IFS-Format nach, ohne Originalinhalte zu kopieren
- Für den produktiven Einsatz müssen Sie eigene, abstrahierte Anforderungen pflegen

### Haftungsausschluss

Diese Software ist ein **Prototyp** für Demonstrationszwecke:
- Keine Garantie für Vollständigkeit oder Richtigkeit
- Nicht für den produktiven Einsatz ohne weitere Anpassung gedacht
- Keine Rechtsberatung - konsultieren Sie IFS-Experten

### Datenschutz

- SQLite-Datenbank liegt lokal
- Keine Datenübertragung an Dritte
- Für Produktivbetrieb: DSGVO-konforme Datenbanknutzung sicherstellen

---

## 🔜 Roadmap

- [ ] PDF/Word-Export
- [ ] Mehrsprachigkeit (DE/EN)
- [ ] Benutzerverwaltung
- [ ] n8n-Integration
- [ ] Import-Funktionen für strukturierte IFS-Daten
- [ ] Versionierung generierter Dokumente
- [ ] Benachrichtigungen bei neuen IFS-Versionen
- [ ] Audit-Trail
- [ ] Dashboard mit Statistiken

---

## 📞 Support & Kontakt

Bei Fragen oder Problemen:

1. Prüfe die API-Dokumentation: http://localhost:8000/api/docs
2. Konsultiere diese README
3. Kontaktiere den Entwickler

---

## 📄 Lizenz

Dieses Projekt ist ein Prototyp für den privaten/internen Gebrauch.

---

**Viel Erfolg mit der IFS Comparison Platform!** 🚀
