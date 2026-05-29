#!/bin/bash
# SIN-Hermes-TikTok-Affiliate-Bundle Installer
# Hermes Browser-Agent für TikTok Affiliate Automatisierung

set -e
BUNDLE_DIR="$HOME/.hermes/bundles/tiktok-affiliate"

echo "📦 SIN-Hermes-TikTok-Affiliate-Bundle"
echo "   Hermes Browser-Agent für TikTok Affiliate Posts"
echo ""

# Clone
if [ -d "$BUNDLE_DIR" ]; then
    echo "   🔄 Update..."
    cd "$BUNDLE_DIR" && git pull
else
    echo "   📥 Clone..."
    git clone https://github.com/SIN-Hermes-Bundles/SIN-Hermes-TikTok-Affiliate-Bundle.git "$BUNDLE_DIR"
fi

# Skills installieren
echo "   🧠 Skills installieren..."
mkdir -p ~/.hermes/skills/tiktok/
cp -r "$BUNDLE_DIR/skills/"* ~/.hermes/skills/tiktok/

# Config Template
if [ ! -f "$BUNDLE_DIR/config/tiktok.json" ]; then
    echo "   ⚙️  Config erstellen..."
    cp "$BUNDLE_DIR/config/tiktok.json" "$BUNDLE_DIR/config/tiktok.json"
    echo "   ⚠️  Bitte TikTok Email/Passwort in config/tiktok.json eintragen!"
fi

echo ""
echo "✅ Fertig!"
echo ""
echo "Nutzung:"
echo "  cd $BUNDLE_DIR"
echo "  python3 -m src.cli --action plan --keyword skincare --video video.mp4"
echo ""
echo "Skills:"
echo "  hermes skill tiktok-login"
echo "  hermes skill tiktok-upload-video --video video.mp4"
echo "  hermes skill tiktok-tag-product --product 'Produktname'"
echo "  hermes skill tiktok-publish"
