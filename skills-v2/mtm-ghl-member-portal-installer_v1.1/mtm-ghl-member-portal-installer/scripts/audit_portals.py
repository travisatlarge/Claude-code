#!/usr/bin/env python3
"""Score GoHighLevel course products against the MTM Portal Standard.

Reads a saved list-courses JSON file (the HighLevel MCP result) from disk.
Makes no network calls, reads no credentials, sends nothing, schedules nothing.
Prints a drift table and writes proposed API change sets for the owner to review.

Usage:
  python3 audit_portals.py courses.json --reference PRODUCT_ID [--standard standard.json]
         [--categories categories.json] [--out changesets.json] [--state state.json]

categories.json (optional): {"PRODUCT_ID": [list-categories result items], ...}.
With it, C2 checks that every module's commentPermission is hidden.
"""
import argparse, json, re, sys
from datetime import date

DEFAULT_STANDARD = {
    "instructorHeading": "Created by",
    "instructorName": "Travis & Joy Houston",
    "instructorTitle": "Founders of Map To Millions",
    "commentPrivacy": "instructorOnly",
    "templateId": "NeoClassic",
    "minDescription": 150,
    "maxDescription": 700,
    "blockedTitleWords": ["do not use", "in-progress", "in progress", "test", "copy of", "draft"],
}

def find_products(obj):
    if isinstance(obj, list) and obj and isinstance(obj[0], dict) and "title" in obj[0]:
        return obj
    if isinstance(obj, dict):
        for v in obj.values():
            r = find_products(v)
            if r:
                return r
    return None

def as_dict(v):
    if isinstance(v, str):
        try:
            return json.loads(v)
        except ValueError:
            return {}
    return v if isinstance(v, dict) else {}

def hero_bg(settings):
    css = settings.get("styles", "") if isinstance(settings, dict) else ""
    m = re.search(r"hero-image::before\s*\{[^}]*background-image:\s*url\(([^)]+)\)", css)
    return m.group(1) if m else ""

def score(p, std):
    c = as_dict(p.get("customizations"))
    s = as_dict(c.get("settings"))
    title = p.get("title") or ""
    desc = (p.get("description") or "").strip()
    out = []
    def add(code, status, note):
        out.append({"code": code, "status": status, "note": note})
    low = title.lower()
    if not title.strip():
        add("T1", "MISSING", "no title")
    elif "  " in title or any(w in low for w in std["blockedTitleWords"]):
        add("T1", "CHECK", "title has a double space or an internal label")
    else:
        add("T1", "PASS", "")
    n = len(desc)
    if n == 0:
        add("D1", "MISSING", "no description")
    elif n < std["minDescription"]:
        add("D1", "CHECK", f"thin description ({n} characters)")
    elif n > std["maxDescription"]:
        add("D1", "CHECK", f"long description ({n} characters)")
    else:
        add("D1", "PASS", f"{n} characters")
    for code, key, label in [("P1", None, "thumbnail"), ("L1", "logoImage", "logo"),
                             ("F1", "favicon", "favicon"), ("H1", "instructorHeadshot", "headshot")]:
        val = p.get("posterImage") if key is None else c.get(key)
        add(code, "PASS" if val else "MISSING", "" if val else f"no {label}")
    for code, key in [("I1", "instructorHeading"), ("I2", "instructorName"), ("I3", "instructorTitle")]:
        val = (c.get(key) or "").strip()
        add(code, "PASS" if val == std[key] else "FIX", "" if val == std[key] else f"is '{val}'")
    cp = p.get("commentPrivacy")
    add("C1", "PASS" if cp == std["commentPrivacy"] else "FIX", "" if cp == std["commentPrivacy"] else f"is '{cp}'")
    tid = c.get("templateId")
    if not s:
        add("TH1", "UI", "no theme settings saved: apply the theme in Customize")
    elif tid != std["templateId"]:
        add("TH1", "UI", f"templateId is '{tid}': apply the theme in Customize")
    else:
        add("TH1", "PASS", "UNVERIFIED: templateId match only")
    add("HB1", "PASS" if hero_bg(s) else "UI", "" if hero_bg(s) else "no hero background found")
    return out

def score_modules(cats):
    """C2: every module (category) has comments hidden. cats is None when not read."""
    if cats is None:
        return {"code": "C2", "status": "MISSING", "note": "modules not read: run list-categories"}, []
    bad = [c for c in cats if isinstance(c, dict) and c.get("commentPermission") != "hidden"]
    if not bad:
        return {"code": "C2", "status": "PASS", "note": f"{len(cats)} modules hidden"}, []
    note = f"{len(bad)} of {len(cats)} modules not hidden"
    return {"code": "C2", "status": "FIX", "note": note}, [
        {"categoryId": c.get("id"), "title": c.get("title"),
         "current": c.get("commentPermission"), "proposed": "hidden"} for c in bad]

def change_set(p, ref, std, checks):
    """Only API-writable fields, only values the standard or the reference product fixes.
    Copy (title, description) is never proposed here: it goes to the copy step."""
    c = as_dict(p.get("customizations"))
    rc = as_dict(ref.get("customizations")) if ref else {}
    fields = {}
    bad = {x["code"] for x in checks if x["status"] in ("FIX", "MISSING")}
    if "C1" in bad:
        fields["commentPrivacy"] = {"current": p.get("commentPrivacy"), "proposed": std["commentPrivacy"]}
    for code, key in [("I1", "instructorHeading"), ("I2", "instructorName"), ("I3", "instructorTitle")]:
        if code in bad:
            fields[f"customizations.{key}"] = {"current": c.get(key), "proposed": std[key]}
    for code, key in [("L1", "logoImage"), ("F1", "favicon"), ("H1", "instructorHeadshot")]:
        if code in bad and rc.get(key):
            fields[f"customizations.{key}"] = {"current": c.get(key), "proposed": rc.get(key)}
    return fields

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("courses")
    ap.add_argument("--reference", required=True, help="product id of the reference build")
    ap.add_argument("--standard")
    ap.add_argument("--categories", help="JSON: product id to list-categories items")
    ap.add_argument("--out", default="changesets.json")
    ap.add_argument("--state", default="audit-state.json")
    a = ap.parse_args()
    std = dict(DEFAULT_STANDARD)
    if a.standard:
        std.update(json.load(open(a.standard)))
    products = find_products(json.load(open(a.courses)))
    if not products:
        print("MISSING: no course products found in the file")
        sys.exit(1)
    ref = next((p for p in products if p.get("id") == a.reference), None)
    if not ref:
        print("MISSING: reference product id not in the file. Logo, favicon and headshot fixes are skipped.")
    cats_by_product = json.load(open(a.categories)) if a.categories else {}
    try:
        prev = json.load(open(a.state))
    except (OSError, ValueError):
        prev = {}
    rows, sets, state = [], [], {"date": date.today().isoformat(), "products": {}}
    for p in sorted(products, key=lambda x: x.get("libraryOrder") or 0):
        checks = score(p, std)
        c2, module_fixes = score_modules(cats_by_product.get(p["id"]) if a.categories else None)
        if a.categories:
            checks.append(c2)
        open_codes = sorted(x["code"] for x in checks if x["status"] != "PASS")
        state["products"][p["id"]] = open_codes
        rows.append((p.get("title") or "(no title)", p["id"], checks))
        cs = change_set(p, ref, std, checks)
        if cs or module_fixes:
            entry = {"productId": p["id"], "title": p.get("title"), "fields": cs}
            if module_fixes:
                entry["modules"] = module_fixes
            sets.append(entry)
    if prev.get("products") == state["products"]:
        print("No change since the last audit on " + prev.get("date", "an earlier run") + ".")
        return
    print("| Product | Open checks |")
    print("|---|---|")
    for title, pid, checks in rows:
        bad = [f"{x['code']} {x['status']}" + (f" ({x['note']})" if x["note"] else "") for x in checks if x["status"] != "PASS"]
        print(f"| {title} | {'; '.join(bad) if bad else 'meets the standard'} |")
    json.dump(sets, open(a.out, "w"), indent=2)
    json.dump(state, open(a.state, "w"), indent=2)
    print(f"\n{len(sets)} proposed change sets written to {a.out}. Nothing was sent to GoHighLevel.")

if __name__ == "__main__":
    main()
