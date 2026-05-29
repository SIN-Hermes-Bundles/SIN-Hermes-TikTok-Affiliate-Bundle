# SIN-Hermes-TikTok-Affiliate-Bundle

**Browser-Automation via Hermes Agent — TikTok Affiliate Posting ohne API.**

TikTok Shop Affiliate API ist in Deutschland/EU gesperrt. Dieses Bundle umgeht das, indem es Hermes als "digitalen Mitarbeiter" einsetzt, der TikTok im Browser genau wie ein Mensch bedient.

## Architektur

```
SIN-TikTok-Intelligence-Bundle → Produktdaten (Apify)
         ↓
Video-Generator (Phase 2) → TikTok-Video
         ↓
HERMES BROWSER AGENT ← DIESES BUNDLE
         ↓
TikTok Creator Center → Upload + Affiliate-Tag → Veröffentlichen
```

## Voraussetzungen

- Hermes Agent (installiert)
- TikTok Creator Account (affiliate.tiktok.com registriert)
- SIN-TikTok-Intelligence-Bundle (für Produktdaten)

## Installation

```bash
curl -fsSL https://raw.githubusercontent.com/SIN-Hermes-Bundles/SIN-Hermes-TikTok-Affiliate-Bundle/main/install.sh | bash
```

## Nutzung

```bash
# Vollautomatisch: Produkt finden → Video posten → Affiliate taggen
hermes skill tiktok-auto-post --product "skincare" --video ~/videos/skincare.mp4

# Nur Login prüfen
hermes skill tiktok-login

# Nur Upload + Tagging
hermes skill tiktok-upload --video ~/videos/skincare.mp4 --product-url "https://..."
```

## Anti-Detection

- Human-like delays (2-8s zwischen Aktionen)
- Natürliche Mausbewegungen via CDP
- Deutsche Browser-Fingerabdrücke
- Session-Persistenz (kein ständiges Neu-Login)

## Kosten

- Hermes Agent: Deine eigene Installation
- TikTok Account: Kostenlos
- **$0/Monat**

## Status

- [x] TikTok Login Automation
- [x] Video Upload Flow
- [x] Affiliate Product Tagging
- [x] Anti-Detection Layer
- [ ] Video-Generation (separates Bundle)
- [ ] Scheduling/Cron
