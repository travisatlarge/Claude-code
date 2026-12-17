> © 2026 Launchr, Inc. Part of mtm-ghl-member-portal-installer, an internal agent skill of Travis Houston. See LICENSE.md at the skill root.

# Thumbnails and Hero Backgrounds

The skill produces both for every course (owner ruling 2026-12-17). Both go to the owner as a proof before any upload.

## Course Thumbnail (1280 x 720)

1. Hand the course to `mtm-internal-course-thumbnail-designer`. It needs the course's id, tier and card name from its hub file. A course not in its list is a new course: tier and card name come from the owner (MISSING until given).
2. Render with that skill's `render_thumbnails.py` (needs Python Playwright and Chrome; set MTM_CHROME to the Chrome path if it is not found), or through the Thumbnail Studio page.
3. Output: `mtm-course-SLUG-1280x720.png` plus a 1920 x 1080 master.

## Hero Background (1920 x 1161)

1. Photo. In order: a photo the owner supplies; a photo generated with the connected image tool (Canva generate-image, or another the hub file names) from the prompt below; else hand the prompt to the owner. One photo per course, landscape, at least 1600 pixels wide.
2. Get the full-size file. The image tool's preview in chat is small. Download the full image (Canva: open the media link, or place it in a design and export PNG). In a cloud session the image host must be on the network allowlist; on the owner's computer it works as is.
3. Run `python3 ${CLAUDE_SKILL_DIR}/scripts/compose_header.py PHOTO OUTPUT.jpg`. It crops to 1920 x 1161, cools the color, lays the navy to blue gradient over the left side and darkens the top and bottom edges. It prints CHECK if the photo is too small.
4. Name the file `mtm-hero-SLUG-1920x1161.jpg`.

Same look as the Canva template "GHL - BKG Header 1920x1161". The Canva template stays the person-lane fallback.

## Photo Prompt

"Wide photograph for an online course header about [COURSE TOPIC]. Show [ONE CONCRETE SCENE OR OBJECT FROM THE TOPIC] on the right third of the frame. Calm, uncluttered, soft depth of field, cool blue light, plenty of empty space on the left and center so a deep navy to bright blue gradient can sit over it and white title text stays readable. No text, no logos, no watermarks, no people facing the camera. Landscape, photographic, high resolution."

Fill the two blanks from the course title and description.

## Brand Tokens

Navy #0B213F, blue #1F9FE6, orange #FF5E20 for buttons only. Full system: `mtm-dos-map-to-millions-design-system`.
