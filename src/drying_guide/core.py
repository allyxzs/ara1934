"""Dehydrator batch planning: yield, time by thickness/temperature, safety ranges."""

# fresh moisture %, target moisture %, base hours at 5 mm / recommended temp,
# recommended temp range C, prep note
ITEMS = {
    "apple": dict(moisture=86, target=20, hours=8, temp=(52, 60),
                  prep="core and slice; lemon-water dip against browning"),
    "mango": dict(moisture=83, target=18, hours=10, temp=(52, 60),
                  prep="ripe but firm; 5 mm cheeks, no added sugar needed"),
    "tomato": dict(moisture=94, target=15, hours=12, temp=(52, 60),
                   prep="halve cherry tomatoes skin-side down; salt lightly"),
    "herbs": dict(moisture=80, target=10, hours=3, temp=(35, 46),
                  prep="whole sprigs, low heat to keep color and aroma"),
    "beef-jerky": dict(moisture=72, target=25, hours=6, temp=(63, 71),
                       prep="lean strips 5 mm, marinade, then lethality heat step"),
    "banana": dict(moisture=75, target=18, hours=9, temp=(52, 60),
                   prep="ripe slices; lemon dip; leathery, not crisp"),
}


def plan_drying(req):
    item = req.get("item")
    if item not in ITEMS:
        raise ValueError("unknown item: %s" % item)
    spec = ITEMS[item]
    fresh_g = float(req.get("fresh_g", 0))
    thickness = float(req.get("thickness_mm", 0))
    temp_c = float(req.get("temp_c", 0))
    if not 100 <= fresh_g <= 20000:
        raise ValueError("fresh_g must be between 100 and 20000")
    if not 2 <= thickness <= 15:
        raise ValueError("thickness_mm must be between 2 and 15")
    if not 30 <= temp_c <= 80:
        raise ValueError("temp_c must be between 30 and 80")

    solids = fresh_g * (1 - spec["moisture"] / 100)
    dried_g = solids / (1 - spec["target"] / 100)
    yield_pct = dried_g / fresh_g * 100
    water_removed = fresh_g - dried_g
    # Time scales with thickness squared-ish and speeds up with temperature.
    hours = spec["hours"] * (thickness / 5) ** 1.5
    rec_mid = sum(spec["temp"]) / 2
    hours *= max(0.6, min(1.8, 1 - (temp_c - rec_mid) * 0.03))
    hours = round(hours * 2) / 2

    warnings = []
    lo, hi = spec["temp"]
    if temp_c < lo:
        warnings.append("Below the recommended %d-%d C range: drying drags and mold risk rises." % (lo, hi))
    if temp_c > hi:
        warnings.append("Above the recommended %d-%d C range: case hardening can trap moisture inside." % (lo, hi))
    if item == "beef-jerky":
        warnings.append("Jerky safety: heat meat to 71 C (160 F) as a lethality step before or after drying, per official guidance.")
    if thickness > 8 and item != "herbs":
        warnings.append("Thick slices dry unevenly: check the thickest piece for moist spots.")
    warnings.append("Estimate only: condition dried food in a sealed jar for a week, shake daily, discard anything moldy or off-smelling. Does not replace official food-safety guidance.")

    rows = [
        {"label": "Food · " + item, "value": "%d g fresh" % round(fresh_g), "note": spec["prep"]},
        {"label": "Dried yield", "value": "%d g" % round(dried_g),
         "note": "%.0f%% of fresh weight" % yield_pct},
        {"label": "Water removed", "value": "%d g" % round(water_removed),
         "note": "fresh moisture %d%% → target %d%%" % (spec["moisture"], spec["target"])},
        {"label": "Drying time", "value": "%.1f h" % hours,
         "note": "%.0f mm slices at %.0f C (recommended %d-%d C)" % (thickness, temp_c, lo, hi)},
        {"label": "Doneness check", "value": "cool, then bend",
         "note": "no moist spots; leathery for fruit, crackly for herbs"},
        {"label": "Storage", "value": "sealed jar, dark",
         "note": "condition 7 days first; label with the date"},
    ]
    return {
        "item": item, "fresh_g": round(fresh_g), "thickness_mm": thickness,
        "temp_c": temp_c, "dried_g": round(dried_g), "yield_pct": round(yield_pct, 1),
        "water_removed_g": round(water_removed), "hours": hours,
        "target_moisture_pct": spec["target"],
        "rows": rows, "warnings": warnings,
        "chart": [["fresh", round(fresh_g), "#a78bfa"],
                  ["dried", round(dried_g), "#38bdf8"],
                  ["water removed", round(water_removed), "#4ade80"]],
    }


def demo_request():
    return {"item": "mango", "fresh_g": 1000, "thickness_mm": 5, "temp_c": 57}
