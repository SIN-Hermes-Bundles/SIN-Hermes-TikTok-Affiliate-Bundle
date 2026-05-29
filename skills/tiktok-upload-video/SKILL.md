---
description: Hermes lädt ein Video auf TikTok hoch und setzt Caption + Hashtags.
trigger:
  - upload tiktok video
  - tiktok upload
  - video hochladen tiktok
---

# TikTok Video Upload

## Ziel
Video-Datei auf TikTok Creator Center hochladen, Caption setzen, Hashtags hinzufügen.

## Voraussetzung
- TikTok Login muss aktiv sein (Session-Cookies geladen)
- Video-Datei muss lokal existieren (.mp4, 9:16 Format)

## Flow

### Step 1: Creator Center öffnen
- `browser_navigate("https://www.tiktok.com/creator-center/upload")`
- Warte 3-5 Sekunden
- `browser_snapshot` — Upload-Interface identifizieren

### Step 2: Datei auswählen
- `browser_cdp` mit `Runtime.evaluate`:
  ```js
  // Klick auf Upload-Zone, dann Datei auswählen
  const input = document.querySelector('input[type="file"]');
  if (input) {
    // Datei-Pfad relativ zur Browser-Session
    input.files = ... // File API
  }
  ```
- **Alternative:** `browser_click` auf Upload-Button, dann macOS-Dialog via AppleScript:
  ```bash
  osascript -e 'tell app "System Events" to keystroke "G" using {command down, shift down}'  # Dateipfad
  ```

### Step 3: Video-Processing abwarten
- TikTok verarbeitet das Video (5-30 Sekunden)
- `browser_snapshot` wiederholen bis Fortschrittsbalken weg ist
- Video-Preview sollte sichtbar sein

### Step 4: Caption schreiben
- `browser_type` auf Caption-Feld
- Text: Produktname + Keywords + Call-to-Action
- Beispiel: "🔥 {produkt_name} ist DER Trend! Hier mein ehrlicher Test. Link in Bio → #tiktokmademebuyit #viral"

### Step 5: Hashtags
- `browser_type` auf Caption-Feld (weiter tippen)
- 3-5 relevante Hashtags aus Intelligence-Daten
- Format: `#hashtag1 #hashtag2 #hashtag3`

### Step 6: Cover auswählen (optional)
- Falls gewünscht: "Select cover" → Thumbnail auswählen

## Pitfalls
- Video-Format: 9:16, MP4, mind. 720p
- Max. Länge: 10 Minuten (besser: 15-60 Sekunden)
- Nicht auf "Post" klicken — das macht `tiktok-publish` Skill

## Verifikation
- Video-Preview sichtbar
- Caption-Feld gefüllt
- Keine Upload-Errors (rote Banner)
