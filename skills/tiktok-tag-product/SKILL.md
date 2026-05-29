---
description: Hermes sucht und taggt ein TikTok Shop Affiliate-Produkt im Upload-Flow.
trigger:
  - tag tiktok product
  - affiliate produkt taggen
  - produkt verlinken tiktok
---

# TikTok Affiliate Product Tagging

## Ziel
Im TikTok Upload-Flow das Affiliate-Produkt finden und dem Video hinzufügen.

## Voraussetzung
- Video muss bereits im Upload-Flow sein (nach `tiktok-upload-video`)
- Produktname oder URL bekannt (aus Intelligence Bundle)

## Flow

### Step 1: "Add link" oder "Add product" finden
- `browser_snapshot` — Nach "Add link", "Add product", "Shopping" oder Link-Symbol suchen
- Button ref merken

### Step 2: Affiliate-Picker öffnen
- `browser_click` auf den Button
- Warte 2-4 Sekunden
- `browser_snapshot` — Popup/Modal mit Produktsuche sollte erscheinen

### Step 3: Produkt suchen
- Suchfeld im Modal finden (ref aus Snapshot)
- `browser_type` → Produktname aus Intelligence-Daten
- Warte 3-5 Sekunden auf Suchergebnisse
- `browser_snapshot` — Ergebnisliste analysieren

### Step 4: Produkt auswählen
- Erstes/zutreffendstes Ergebnis identifizieren
- Prüfen: Name + Preis stimmen mit Intelligence-Daten überein
- `browser_click` auf "Add" oder "Select" Button beim richtigen Produkt

### Step 5: Bestätigen
- Produkt sollte jetzt im Upload-Flow angezeigt werden
- Name + Preis + Commission (falls sichtbar) prüfen
- Modal schließen (falls nicht automatisch)

## Fallback: URL-basierte Suche
- Falls Produktsuche nichts findet:
- Direkte TikTok Shop URL aus Intelligence Bundle verwenden
- `browser_type` → ganze URL ins Suchfeld
- Oder: `browser_navigate` zur Produktseite → "Promote" Button finden

## Pitfalls
- Manche Produkte haben KEIN Open-Affiliate → nicht taggbar
- "Product not available in your region" → anderes Produkt wählen
- Suchfeld manchmal versteckt unter "More options"
- Maximal 1 Produkt pro Video im Standard-Flow

## Verifikation
- Produktname im Upload-Flow sichtbar
- Affiliate-Symbol/Commission-Anzeige (falls sichtbar)
- Keine rote Error-Meldung
