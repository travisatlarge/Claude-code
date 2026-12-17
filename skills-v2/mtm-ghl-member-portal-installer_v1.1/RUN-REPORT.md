# Run Report: mtm-ghl-member-portal-installer v1.1

Date: 2026-12-17. Build standard 1.4. Checker: PASS (46 checks, 0 fail, 2 warn).

## What changed from v1.0
- Owner rulings 1 to 4 written into references/portal-standard.md.
- Three lanes: API (HighLevel connection), browser (Claude in Chrome), person (owner only).
- New: create-course, update-category (module comments), update-offer for future buyers, image uploads, hero background production.
- New files: references/browser-lane.md, scripts/compose_header.py, scripts/upload_media.py (OWNER-GATE, dry run by default).
- Audit adds C2 (module comments hidden) with `--categories`.
- Fixed: v1.0 said module comments were UI only. They are in the API.
- Fixed: the offers step no longer tells anyone to remove and re-add a course to reach the existing-members dialog (that would take the course from every member).

## Tested here
- audit_portals.py on the live 21-product read with a categories file: C2 PASS and FIX both scored.
- upload_media.py dry run: checks the file, prints what it would send, sends nothing.
- Thumbnail render for The CRM Setup Sprint: all checks pass.
- Hero background: Canva photo plus compose_header.py, 1920 x 1161, looks right but soft (only a preview-size photo came back in the cloud).

## CHECK items for the owner
1. Seat map: course products are not a mapped object, and Payments is R while update-offer is a write. Proposed fix: add a "Courses and offers" object to the seat map with D for this seat.
2. Scoped ceiling now covers create-course, update-category, uploads and update-offer, not only "publishing a signed-off page".
3. Write permission is unverified: the first approved write proves courses.write and medias.write.
4. Hero background through the API settings swap is UNVERIFIED until one live run.
5. Captions toggle behavior is UNVERIFIED: check one lesson in member preview.
6. Upload endpoint and Version header are UNVERIFIED until the first approved upload.
7. Full-size Canva download needs a Canva download host allowed in the cloud, or the run happens on the owner's computer.
8. The thumbnail registry has no entry for Map to Millions Tutorials: needs a tier and card name.

## Proof
NOT RUN. Cases updated for v1.1. The run needs fresh subagents and the owner's yes.
