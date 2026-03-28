import json

print("🔄 Loading suggestion data...")

with open("data/zatch_products.json", encoding="utf-8") as f:
    products = json.load(f)["products"]

print("✅ Suggestion data loaded!")