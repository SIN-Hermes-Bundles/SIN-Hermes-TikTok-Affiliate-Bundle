---
description: Hermes loggt sich bei TikTok Creator Center ein. Mit Cookie-Persistenz für spätere Sessions.
trigger:
  - tiktok login
  - tiktok einloggen
  - login tiktok
---

# TikTok Login Automation

## Ziel
Hermes öffnet TikTok im Browser und loggt sich ein. Session-Cookies werden für spätere Runs gespeichert.

## Vorbereitung
1. Config-Datei prüfen: `config/tiktok.json` muss Email + Passwort enthalten
2. NICHT im Code hardcoden — aus Umgebungsvariablen oder Config lesen

## Flow

### Step 1: Session prüfen
- `browser_navigate("https://www.tiktok.com")`
- `browser_snapshot` — prüfen ob Avatar/Profilbild sichtbar (bereits eingeloggt)
- Falls Profilbild → Session aktiv → **SKIP LOGIN, weiter zu Step 5**

### Step 2: Login-Seite
- `browser_navigate("https://www.tiktok.com/login")`
- Warte 3-5 Sekunden (Seite lädt)
- `browser_snapshot` — Login-Formular identifizieren

### Step 3: Anmelde-Option wählen
- Auf "Use phone / email / username" klicken (NICHT "Continue with Google/Apple/Facebook")
- Warte 2-4 Sekunden

### Step 4: Email + Passwort eingeben
- `browser_type` auf Email-Feld (ref aus Snapshot)
- `browser_type` auf Passwort-Feld (ref aus Snapshot)
- Warte 2 Sekunden
- `browser_click` auf "Log in" Button

### Step 5: 2FA/CAPTCHA behandeln
- Falls CAPTCHA erscheint: puzzle slider, vision check
- Falls 2FA-Code: User muss Code eingeben (kann nicht automatisiert werden)
- Warte bis Login bestätigt

### Step 6: Cookie speichern
- `browser_cdp` → Network.getAllCookies → als JSON speichern unter `~/.hermes/tiktok_cookies.json`

## Pitfalls
- TikTok zeigt manchmal "Verify with phone" — das ist manuell. User informieren.
- "Too many login attempts" → 30+ Minuten warten
- Deutsche IP erforderlich für EU-Accounts

## Verifikation
- Avatar-Icon erscheint oben rechts
- Keine "Login" Button mehr sichtbar
- Keine Error-Meldung
