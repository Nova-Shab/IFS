# 🚀 Quickstart Guide

Schnellstart für die IFS Comparison Platform in 3 Schritten:

## 1️⃣ Installation

```bash
# Dependencies installieren
pip install -r requirements.txt

# Datenbank initialisieren und Beispieldaten laden
python run.py --seed
```

**Ausgabe:**
```
🌱 Initialisiere Datenbank und lade Seed-Daten...
✓ Datenbank-Tabellen wurden erstellt
🌱 Starte Seed-Prozess...
✅ Seed-Daten erfolgreich erstellt!
   • 3 Branchen
   • 6 Prozesse
   • 5 Requirements (Version 7)
   • 7 Requirements (Version 8)
```

## 2️⃣ Server starten

```bash
python run.py
```

**Ausgabe:**
```
🚀 Starte IFS Comparison Platform...
📍 URL: http://localhost:8000
📚 API Docs: http://localhost:8000/api/docs
```

## 3️⃣ Platform nutzen

### Option A: Web-Interface (empfohlen)

1. Öffne Browser: http://localhost:8000
2. Wähle "IFS Food" als Standard
3. Wähle Version 7 als "Alte Version"
4. Wähle Version 8 als "Neue Version"
5. Klicke "Versionen vergleichen"
6. Wähle Branchen (z.B. "Fleischverarbeitung")
7. Wähle Prozesse (z.B. "Wareneingang", "Produktion", "Reinigung")
8. Klicke "Dokumente generieren"
9. Fertig! 🎉

### Option B: API direkt nutzen

```bash
# Versionen vergleichen
curl -X POST "http://localhost:8000/api/compare" \
  -H "Content-Type: application/json" \
  -d '{"old_version_id": 1, "new_version_id": 2}'

# Dokumente generieren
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

## 📚 Weitere Informationen

- **Vollständige Dokumentation**: Siehe [README.md](README.md)
- **API-Dokumentation**: http://localhost:8000/api/docs
- **Test-Script**: `python test_api.py` (Server muss laufen)

## 🔧 Nützliche Kommandos

```bash
# Datenbank zurücksetzen
python run.py --reset-db

# Server im Dev-Modus (mit Auto-Reload)
python run.py
```

## ❓ Probleme?

- **ModuleNotFoundError**: Dependencies fehlen → `pip install -r requirements.txt`
- **Connection refused**: Server läuft nicht → `python run.py`
- **Leere Datenbank**: Seed-Daten fehlen → `python run.py --seed`

**Viel Erfolg!** 🎉
