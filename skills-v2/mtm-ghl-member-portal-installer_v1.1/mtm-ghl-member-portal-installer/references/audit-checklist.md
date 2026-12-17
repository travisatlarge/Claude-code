> © 2026 Launchr, Inc. Part of mtm-ghl-member-portal-installer, an internal agent skill of Travis Houston. See LICENSE.md at the skill root.

# Audit Checklist

## Check Codes (scored by scripts/audit_portals.py)

| Code | Check | Status when it fails | Fixed by |
|---|---|---|---|
| T1 | Title present, no double space, no internal label | MISSING or CHECK | copy step, owner yes |
| D1 | Description 150 to 700 characters | MISSING or CHECK | copy step, owner yes |
| P1 | Thumbnail set | MISSING | thumbnail designer, owner uploads |
| L1 | Logo set | MISSING | change card, from the reference build |
| F1 | Favicon set | MISSING | change card, from the reference build |
| H1 | Instructor headshot set | MISSING | change card, from the reference build |
| I1 | Instructor heading matches the standard | FIX | change card |
| I2 | Instructor name matches the standard | FIX | change card |
| I3 | Instructor title matches the standard | FIX | change card |
| C1 | Comment privacy is instructorOnly | FIX | change card |
| C2 | Every module's comments hidden (needs `--categories`) | FIX or MISSING | change card, update-category per module |
| TH1 | Theme settings saved with the standard templateId | UI | UI checklist |
| HB1 | Hero background present | UI | header step, UI checklist |

PASS on TH1 is UNVERIFIED: it matches the id, not the look.

## UI-Only Checks (the VA or owner ticks these in GHL)

1. Course tags unselected.
2. Learning experience toggles per portal-standard.md, captions toggle ON.
3. Captions check: open one lesson in member preview; captions start off and a CC button is there. If captions show by default, set the toggle back and report CHECK.
4. No credential attached. No community group.
5. Current Theme reads MTM PORTAL v2 (Blue Sidebar), Active.
6. Hero Course Title, short description, button COMPLETE THE COURSE.
7. Sidebar instructor block matches the standard; Lesson page shows the same block.
8. Save Changes clicked.
9. Viewed as a member: card, hover description and Created By line show.

## Report Order

Worst first: products members can open today (in a published offer) before parked ones. Within a product: copy, then API fixes, then UI items.
