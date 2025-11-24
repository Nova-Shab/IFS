#!/usr/bin/env python3
"""
Test-Script für die IFS Comparison Platform API

Stellt sicher, dass die Server läuft und testet grundlegende Funktionalität.
"""

import requests
import json
from time import sleep

BASE_URL = "http://localhost:8000/api"

def test_health():
    """Test Health Check"""
    print("📋 Teste Health Check...")
    response = requests.get(f"{BASE_URL}/health")
    print(f"   Status: {response.status_code}")
    print(f"   Response: {response.json()}")
    assert response.status_code == 200
    print("   ✅ Health Check OK\n")


def test_get_standards():
    """Test Standards abrufen"""
    print("📋 Teste GET /standards...")
    response = requests.get(f"{BASE_URL}/standards")
    print(f"   Status: {response.status_code}")
    data = response.json()
    print(f"   Anzahl Standards: {len(data)}")
    print(f"   Standards: {[s['name'] for s in data]}")
    assert response.status_code == 200
    assert len(data) > 0
    print("   ✅ Standards OK\n")
    return data[0]['id']


def test_get_versions(standard_id):
    """Test Versionen abrufen"""
    print(f"📋 Teste GET /standards/{standard_id}/versions...")
    response = requests.get(f"{BASE_URL}/standards/{standard_id}/versions")
    print(f"   Status: {response.status_code}")
    data = response.json()
    print(f"   Anzahl Versionen: {len(data)}")
    print(f"   Versionen: {[v['version_number'] for v in data]}")
    assert response.status_code == 200
    assert len(data) >= 2
    print("   ✅ Versionen OK\n")
    return data[0]['id'], data[1]['id']


def test_get_industries():
    """Test Branchen abrufen"""
    print("📋 Teste GET /industries...")
    response = requests.get(f"{BASE_URL}/industries")
    print(f"   Status: {response.status_code}")
    data = response.json()
    print(f"   Anzahl Branchen: {len(data)}")
    print(f"   Branchen: {[i['name'] for i in data]}")
    assert response.status_code == 200
    print("   ✅ Branchen OK\n")
    return [i['id'] for i in data[:1]]  # Erste Branche


def test_get_processes():
    """Test Prozesse abrufen"""
    print("📋 Teste GET /processes...")
    response = requests.get(f"{BASE_URL}/processes")
    print(f"   Status: {response.status_code}")
    data = response.json()
    print(f"   Anzahl Prozesse: {len(data)}")
    print(f"   Prozesse: {[p['name'] for p in data]}")
    assert response.status_code == 200
    print("   ✅ Prozesse OK\n")
    return [p['id'] for p in data[:3]]  # Erste 3 Prozesse


def test_compare_versions(old_version_id, new_version_id):
    """Test Versionsvergleich"""
    print(f"📋 Teste POST /compare (v{old_version_id} vs v{new_version_id})...")
    response = requests.post(
        f"{BASE_URL}/compare",
        json={
            "old_version_id": old_version_id,
            "new_version_id": new_version_id
        }
    )
    print(f"   Status: {response.status_code}")
    data = response.json()
    summary = data['summary']
    print(f"   Neue Anforderungen: {summary['new_count']}")
    print(f"   Geänderte Anforderungen: {summary['changed_count']}")
    print(f"   Entfallene Anforderungen: {summary['removed_count']}")
    print(f"   Unverändert: {summary['same_count']}")
    assert response.status_code == 200
    print("   ✅ Versionsvergleich OK\n")


def test_generate_documents(standard_id, old_version_id, new_version_id, industry_ids, process_ids):
    """Test Dokumentgenerierung"""
    print("📋 Teste POST /generate-documents...")
    response = requests.post(
        f"{BASE_URL}/generate-documents",
        json={
            "standard_id": standard_id,
            "old_version_id": old_version_id,
            "new_version_id": new_version_id,
            "industry_ids": industry_ids,
            "process_ids": process_ids
        }
    )
    print(f"   Status: {response.status_code}")
    data = response.json()
    print(f"   Anzahl generierte Dokumente: {data['total_count']}")

    if data['total_count'] > 0:
        print(f"   Beispiel-Dokumente:")
        for doc in data['documents'][:3]:
            print(f"     - {doc['title']} ({doc['document_type']})")

    assert response.status_code == 200
    print("   ✅ Dokumentgenerierung OK\n")


def main():
    """Führe alle Tests aus"""
    print("🧪 Starte API-Tests für IFS Comparison Platform\n")
    print("="*60)

    try:
        # Health Check
        test_health()

        # Standards
        standard_id = test_get_standards()

        # Versionen
        old_version_id, new_version_id = test_get_versions(standard_id)

        # Branchen & Prozesse
        industry_ids = test_get_industries()
        process_ids = test_get_processes()

        # Versionsvergleich
        test_compare_versions(old_version_id, new_version_id)

        # Dokumentgenerierung
        test_generate_documents(
            standard_id,
            old_version_id,
            new_version_id,
            industry_ids,
            process_ids
        )

        print("="*60)
        print("✅ ALLE TESTS ERFOLGREICH!\n")

    except requests.exceptions.ConnectionError:
        print("❌ FEHLER: Kann nicht mit Server verbinden!")
        print("   Bitte starten Sie den Server mit: python run.py")
        return 1
    except AssertionError as e:
        print(f"❌ TEST FEHLGESCHLAGEN: {e}")
        return 1
    except Exception as e:
        print(f"❌ UNERWARTETER FEHLER: {e}")
        import traceback
        traceback.print_exc()
        return 1

    return 0


if __name__ == "__main__":
    import sys
    sys.exit(main())
