# PLAN — SIN-Hermes-TikTok-Affiliate-Bundle

## Problem
TikTok Shop Affiliate API in Deutschland/EU gesperrt.
Keine programmatischen Uploads + Affiliate-Tagging möglich.

## Lösung
Hermes Browser-Agent bedient TikTok Web-Oberfläche wie ein Mensch:
1. Login (mit Cookie-Persistenz)
2. Video-Upload
3. Affiliate-Produkt suchen + taggen
4. Veröffentlichen

TikTok sieht: Normaler User, deutsche IP, menschliches Verhalten.

## Architektur

### Phase 1: Core Browser Skills (HEUTE)
- `tiktok-login` — Einloggen + Session speichern
- `tiktok-upload-video` — Video hochladen + Caption setzen
- `tiktok-tag-product` — Affiliate-Produkt suchen + verlinken
- `tiktok-publish` — Veröffentlichen + verifizieren

### Phase 2: Anti-Detection Layer (HEUTE)
- `src/browser/stealth.py` — Fingerprint-Verschleierung
- `src/browser/human_like.py` — Menschliche Timings, Mausbewegungen
- Cookie-Persistenz zwischen Sessions

### Phase 3: Full Pipeline (HEUTE)
- `src/pipeline/pipeline.py` — Intelligence Bundle → Upload → Tag → Publish
- `src/cli.py` — Ein-Klick Automatisierung

### Phase 4: Scheduling (MORGEN)
- Cron-Job: 1-2 Posts/Tag
- Auto-Content-Plan aus Intelligence-Daten

### Phase 5: Video Generation (SPÄTER)
- Separates Bundle: KI-generierte TikToks
- Integration: Produkt → Video → Post → Affiliate

## Dateien

```
src/
├── browser/
│   ├── stealth.py       # Anti-Detection (Canvas, WebGL, Fonts)
│   └── human_like.py    # Delays, Mouse-Movements, Tipp-Verhalten
├── pipeline/
│   └── pipeline.py      # Full automation flow
└── cli.py               # Ein-Klick Commands

skills/
├── tiktok-login/SKILL.md
├── tiktok-upload-video/SKILL.md
├── tiktok-tag-product/SKILL.md
└── tiktok-publish/SKILL.md

config/
└── tiktok.json          # Credentials (nie committen!)

schedules/
└── daily-affiliate.json # Cron-Konfiguration
```

## Anti-Detection Strategie

1. **Browser-Fingerprint:**
   - Canvas/WebGL noise
   - Deutsche Sprache/Locale
   - Echte Screen-Resolution (1440x900 oder 1920x1080)
   - Standard-Fonts (kein Headless-Detection)

2. **Timing:**
   - 2-8s zwischen Klicks
   - Variable Schreibgeschwindigkeit (50-200ms/Zeichen)
   - "Denkpausen" vor komplexen Aktionen

3. **Session:**
   - Cookies speichern nach Login
   - Nicht bei jedem Run neu einloggen
   - Gleiche IP (kein Proxy-Wechsel)

4. **Content:**
   - Nicht mehr als 2 Posts/Tag
   - Verschiedene Captions, nicht generisch
   - Echte Hashtags aus Intelligence-Daten

## Integration mit Intelligence Bundle

```
Intelligence Bundle: best-deal --keyword "skincare" → Produktdaten
                         ↓
Hermes Affiliate Bundle: tiktok-auto-post --product-data product.json → LIVE
```

## Kosten
- $0/Monat (nur Hermes + TikTok Account)
- Keine API-Keys nötig
- Keine Drittanbieter
