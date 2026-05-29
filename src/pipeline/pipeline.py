"""Full automation pipeline: Intelligence Bundle → TikTok Post.

Flow:
1. Intelligence Bundle → trending product
2. Video file (from video-generator or manual)
3. Hermes Browser Agent → login → upload → tag → publish
"""

import json
import os
import sys
import time
from datetime import datetime
from typing import Optional

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.browser.human_like import HumanLike


class AffiliatePipeline:
    """Steuert den kompletten Affiliate-Post-Flow."""

    def __init__(self, product_data: dict, video_path: str):
        self.product = product_data
        self.video_path = video_path
        self.log = []

    def log_step(self, step: str, status: str, detail: str = ""):
        entry = {
            "time": datetime.now().isoformat(),
            "step": step,
            "status": status,  # "start", "success", "error", "skip"
            "detail": detail,
        }
        self.log.append(entry)
        icon = {"start": "▶", "success": "✅", "error": "❌", "skip": "⏭️"}.get(status, "•")
        print(f"  {icon} {step}: {detail}" if detail else f"  {icon} {step}")

    def generate_caption(self) -> str:
        """Erzeuge menschliche Caption aus Produktdaten."""
        title = self.product.get("title", "Dieses Produkt")
        price = self.product.get("current_price", "")
        shop = self.product.get("seller_name", "")

        templates = [
            f"🔥 {title} — ich bin OBSESSED! {f'Nur ${price}' if price else ''} Wer es noch nicht probiert hat: LAUFEN! 🏃‍♂️💨 #tiktokmademebuyit #viral",
            f"Ehrlicher Test: {title} {f'für ${price}' if price else ''} lohnt sich das? 👀 Mein Fazit nach 1 Woche ↓ #review #honestreview #musthave",
            f"POV: Du findest {title} {f'für nur ${price}' if price else ''} und dein Leben changed sich 😭✨ #founditon #tiktokshop #haul",
            f"Das {title} {f'von {shop}' if shop else ''} geht SO viral right now — {f'${price}' if price else ''} und die Qualität ist CRAZY 🤯 #tiktokfinds #amazonfinds",
            f"Wenn du {title} noch nicht hast... was machst du eigentlich? {f'${price}' if price else ''} Leute, das ist ein STEAL 🥷 #mussmanhaben #deal",
        ]

        import random
        caption = random.choice(templates)

        # Hashtags hinzufügen
        extra_tags = ["#fyp", "#viral", "#germany", "#deutschland"]
        for tag in extra_tags:
            if tag not in caption:
                caption += f" {tag}"

        return caption

    def plan(self) -> dict:
        """Erstelle Plan für Hermes (wird als Skill geladen).

        Returns dict das Hermes als Prompt interpretieren kann.
        """
        caption = self.generate_caption()
        product_name = self.product.get("title", "Produkt")[:50]
        product_url = self.product.get("product_url", "")

        return {
            "phase": "3",
            "steps": [
                {
                    "skill": "tiktok-login",
                    "description": "TikTok Login prüfen/durchführen",
                    "expected_output": "Eingeloggt, Avatar sichtbar",
                },
                {
                    "skill": "tiktok-upload-video",
                    "description": f"Video hochladen: {self.video_path}",
                    "params": {
                        "video_path": self.video_path,
                        "caption": caption,
                    },
                    "expected_output": "Video-Preview sichtbar, Caption gesetzt",
                },
                {
                    "skill": "tiktok-tag-product",
                    "description": f"Produkt taggen: {product_name}",
                    "params": {
                        "product_name": product_name,
                        "product_url": product_url,
                    },
                    "expected_output": "Produkt im Upload-Flow sichtbar",
                },
                {
                    "skill": "tiktok-publish",
                    "description": "Video veröffentlichen",
                    "expected_output": "'Video posted' Bestätigung",
                },
            ],
            "caption": caption,
            "product_name": product_name,
            "product_url": product_url,
            "video_path": self.video_path,
        }

    def verify_post_time(self) -> bool:
        """Prüfe ob jetzt eine gute Zeit zum Posten ist."""
        best_time = HumanLike.best_posting_time_berlin()
        if best_time:
            hour, minute = best_time
            print(f"  🕐 Beste Posting-Zeit: {hour:02d}:{minute:02d} Uhr Berlin")
            return True
        else:
            hour = time.localtime().tm_hour
            print(f"  ⚠️  Außerhalb Prime-Time ({hour:02d}:00). Post trotzdem?")
            return False

    def save_log(self, path: str = "~/.hermes/tiktok_post_log.json"):
        """Speichere Post-Log für Tracking."""
        log_path = os.path.expanduser(path)
        os.makedirs(os.path.dirname(log_path), exist_ok=True)

        # Lade existierendes Log
        existing = []
        if os.path.exists(log_path):
            with open(log_path) as f:
                existing = json.load(f)

        existing.append({
            "timestamp": datetime.now().isoformat(),
            "product": self.product.get("title", "")[:100],
            "product_url": self.product.get("product_url", ""),
            "video_path": self.video_path,
            "log": self.log,
        })

        with open(log_path, "w") as f:
            json.dump(existing, f, indent=2, default=str, ensure_ascii=False)

        print(f"  📋 Log gespeichert: {log_path}")

    def create_hermes_cron_job(self) -> dict:
        """Erstelle Hermes Cron-Job Konfiguration für tägliche Posts.

        Returns dict für cronjob tool.
        """
        return {
            "name": "tiktok-daily-affiliate-post",
            "schedule": "0 13,19 * * *",  # 13:00 und 19:00 Berlin
            "prompt": "Führe SIN-Hermes-TikTok-Affiliate-Bundle aus. "
                      "Lade skills/tiktok-login, skills/tiktok-upload-video, "
                      "skills/tiktok-tag-product, skills/tiktok-publish. "
                      "Finde trending product via SIN-TikTok-Intelligence-Bundle. "
                      "Poste TikTok mit Affiliate-Link.",
            "skills": [
                "tiktok-login",
                "tiktok-upload-video",
                "tiktok-tag-product", 
                "tiktok-publish",
                "sin-tiktok-trend-finder",
            ],
        }
