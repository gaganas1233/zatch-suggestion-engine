import re
from rapidfuzz import fuzz
from data_loader import products


# =========================
# 🔥 CLEAN PRODUCT DATA
# =========================
product_names = []
product_map = {}

for p in products:
    name = p.get("name", "").strip().lower()

    if name:
        product_names.append(name)
        product_map[name] = p.get("_id", "")


# =========================
# 🔤 PREFIX MATCH
# =========================
def prefix_suggestions(query):
    return [p for p in product_names if p.startswith(query)]


# =========================
# 🔎 CONTAINS MATCH (VERY IMPORTANT)
# =========================
def contains_suggestions(query):
    return [p for p in product_names if query in p]


# =========================
# 🔍 FUZZY (LIMITED USE)
# =========================
def fuzzy_suggestions(query):
    results = []

    for p in product_names:
        score = fuzz.partial_ratio(query, p)
        if score > 80:
            results.append((p, score))

    results.sort(key=lambda x: x[1], reverse=True)
    return [r[0] for r in results]


# =========================
# 🚀 MAIN FUNCTION
# =========================
def get_suggestions(query):

    if not query.strip():
        return []

    query = query.lower().strip()

    # 1️⃣ PREFIX (BEST UX)
    prefix = prefix_suggestions(query)
    if prefix:
        return [
            {"id": product_map[p], "name": p.title()}
            for p in prefix[:5]
        ]

    # 2️⃣ CONTAINS (VERY IMPORTANT)
    contains = contains_suggestions(query)
    if contains:
        return [
            {"id": product_map[p], "name": p.title()}
            for p in contains[:5]
        ]

    # 3️⃣ FUZZY (LAST RESORT)
    fuzzy = fuzzy_suggestions(query)
    return [
        {"id": product_map[p], "name": p.title()}
        for p in fuzzy[:5]
    ]