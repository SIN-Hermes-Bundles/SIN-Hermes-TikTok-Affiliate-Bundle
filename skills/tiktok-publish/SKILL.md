---
description: Hermes veröffentlicht das TikTok-Video mit allen Einstellungen und verifiziert den Post.
trigger:
  - publish tiktok
  - tiktok veröffentlichen
  - post tiktok
---

# TikTok Video Publishing

## Ziel
Video mit Caption + Affiliate-Tag final veröffentlichen und Erfolg verifizieren.

## Voraussetzung
- Video hochgeladen (Caption + Hashtags gesetzt)
- Affiliate-Produkt getaggt (falls verfügbar)
- Alle Einstellungen korrekt

## Flow

### Step 1: Letzte Checks
- `browser_snapshot` — Gesamte Upload-Seite prüfen
- Check: Video-Preview OK
- Check: Caption gefüllt
- Check: Produkt getaggt (falls gewollt)
- Check: "Who can watch" = "Everyone" (Public)
- Check: Comments = "Everyone" (für Engagement)
- Check: "Allow Duet/Stitch" = ON (für Viralität)

### Step 2: Post Button
- `browser_click` auf "Post" Button
- **NICHT vor dem Klick warten — TikTok erwartet menschliche Reaktion**
- Warte 15-30 Sekunden (TikTok verarbeitet)

### Step 3: Veröffentlichung verifizieren
- `browser_snapshot` — Seite nach Post prüfen
- Erfolgssignale:
  - "Video posted" oder "Your video is live"
  - "Share" Button erscheint
  - Video-URL in Adressleiste
  - Kein Error-Banner

### Step 4: Post-URL speichern
- `browser_cdp` → `Runtime.evaluate`:
  ```js
  window.location.href  // Enthält Video-URL
  ```
- URL in Log speichern für Tracking

### Step 5: Statistiken abrufen (optional, später)
- Nach 1-2 Stunden: Views, Likes, Comments
- Nach 24 Stunden: Affiliate-Klicks (via TikTok Creator Dashboard)

## Pitfalls
- "Post" Button manchmal inaktiv → prüfen ob alle Pflichtfelder gefüllt
- "Video processing" → warten bis abgeschlossen
- "Community Guidelines" Fehler → Video-Inhalt problematisch
- Post-Button kann deaktiviert sein wenn Musik-/Copyright-Check läuft

## Schedule
- 1-2 Posts pro Tag (nicht mehr)
- Beste Posting-Zeiten: 12:00-14:00 oder 18:00-21:00 deutscher Zeit
- zwischen Posts: mindestens 6 Stunden Abstand

## Verifikation
- "Video posted" Bestätigung sichtbar
- Video-URL gespeichert
- Keine Error-Meldung
- Cookies wieder speichern für nächste Session
