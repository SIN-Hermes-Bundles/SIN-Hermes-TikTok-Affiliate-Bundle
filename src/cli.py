#!/usr/bin/env python3
"""SIN-Hermes-TikTok-Affiliate-Bundle CLI.

Hermes Browser-Agent für TikTok Affiliate Posts.
Umgeht TikTok Shop API-Sperre in Deutschland/EU.

Usage:
    python3 -m src.cli plan --product-data product.json --video video.mp4
    python3 -m src.cli plan --keyword skincare --video video.mp4
    python3 -m src.cli schedule
"""

import argparse
import json
import os
import sys

from src.pipeline.pipeline import AffiliatePipeline


def main():
    parser = argparse.ArgumentParser(
        description="Hermes TikTok Affiliate Automation"
    )
    parser.add_argument("--action", choices=["plan", "schedule", "check-time"],
                        default="plan")
    parser.add_argument("--video", help="Path to video file")
    parser.add_argument("--product-data", help="Path to product JSON")
    parser.add_argument("--keyword", help="Product keyword to search")
    parser.add_argument("--output", help="Output path for plan JSON")

    args = parser.parse_args()

    if args.action == "check-time":
        from src.browser.human_like import HumanLike
        best = HumanLike.best_posting_time_berlin()
        if best:
            print(f"Beste Posting-Zeit: {best[0]:02d}:{best[1]:02d} Berlin")
        else:
            hour = __import__("time").localtime().tm_hour
            print(f"Außerhalb Prime-Time ({hour}:00). Nächste Fenster: 12-14 oder 18-21 Uhr.")
        return

    if args.action == "schedule":
        pipeline = AffiliatePipeline({}, "")
        cron = pipeline.create_hermes_cron_job()
        print("Hermes Cron-Job Konfiguration:")
        print(json.dumps(cron, indent=2, ensure_ascii=False))
        print()
        print("Zum Aktivieren in Hermes:")
        print(f"hermes cron create --name '{cron['name']}' --schedule '{cron['schedule']}' "
              f"--prompt '{cron['prompt']}' --skills {','.join(cron['skills'])}")
        return

    # Load product data
    product = {}
    if args.product_data:
        with open(args.product_data) as f:
            data = json.load(f)
            product = data if isinstance(data, dict) else data[0]
    elif args.keyword:
        # Try Intelligence Bundle
        try:
            sys.path.insert(0, os.path.expanduser(
                "~/SIN-TikTok-Intelligence-Bundle"
            ))
            from src.clients.apify_client import ApifyTikTokShopClient
            shop = ApifyTikTokShopClient()
            research = shop.full_research(args.keyword, max_items=3, region="de")
            products = research.get("products", [])
            if products:
                product = products[0]
                print(f"Gefunden: {product.get('title', 'N/A')[:60]}")
            else:
                print("Keine Produkte gefunden.")
                print("--product-data oder --keyword mit gültigem Apify Token nötig.")
                return
        except ImportError:
            print("Intelligence Bundle nicht installiert.")
            print("Installiere: SIN-TikTok-Intelligence-Bundle")
            return

    if not product or not args.video:
        parser.print_help()
        print("\n--product-data (JSON) + --video (MP4) sind erforderlich")
        return

    # Create pipeline
    pipeline = AffiliatePipeline(product, args.video)

    print("=" * 50)
    print("  TIKTOK AFFILIATE PLAN")
    print("=" * 50)
    print(f"  Produkt: {product.get('title', 'N/A')[:50]}")
    print(f"  Preis: ${product.get('current_price')}")
    print(f"  Shop: {product.get('seller_name')}")
    print(f"  Video: {args.video}")
    print()

    # Check posting time
    pipeline.verify_post_time()
    print()

    # Generate plan
    plan = pipeline.plan()
    print("  Hermes Flow:")
    for i, step in enumerate(plan["steps"], 1):
        print(f"    {i}. {step['description']}")

    print()
    print(f"  Caption: {plan['caption'][:100]}...")
    print()

    # Output
    if args.output:
        with open(args.output, "w") as f:
            json.dump(plan, f, indent=2, default=str, ensure_ascii=False)
        print(f"  Plan gespeichert: {args.output}")
    else:
        print("  Hermes Prompt (in Skills kopieren):")
        print("  ---")
        for step in plan["steps"]:
            print(f"  skill: {step['skill']} — {step['description']}")


if __name__ == "__main__":
    main()
