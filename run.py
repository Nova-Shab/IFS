#!/usr/bin/env python3
"""
Startet die IFS Comparison Platform

Usage:
    python run.py                  # Startet die Anwendung
    python run.py --seed           # Initialisiert DB und lädt Seed-Daten
    python run.py --reset-db       # Löscht DB und erstellt sie neu
"""

import sys
import uvicorn
from app.database import init_db, drop_db
from app.seed_data import seed_database


def main():
    if len(sys.argv) > 1:
        command = sys.argv[1]

        if command == "--seed":
            print("🌱 Initialisiere Datenbank und lade Seed-Daten...")
            init_db()
            seed_database()
            print("\n✅ Fertig! Sie können jetzt die Anwendung starten mit: python run.py")
            return

        elif command == "--reset-db":
            print("⚠️  WARNUNG: Alle Daten werden gelöscht!")
            confirm = input("Fortfahren? (ja/nein): ")
            if confirm.lower() == "ja":
                drop_db()
                init_db()
                seed_database()
                print("\n✅ Datenbank wurde zurückgesetzt und neu befüllt!")
            else:
                print("Abgebrochen.")
            return

        elif command == "--help":
            print(__doc__)
            return

    # Server starten
    print("🚀 Starte IFS Comparison Platform...")
    print("📍 URL: http://localhost:8000")
    print("📚 API Docs: http://localhost:8000/api/docs")
    print("\nDrücken Sie CTRL+C zum Beenden\n")

    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )


if __name__ == "__main__":
    main()
