> © 2026 Launchr, Inc. Part of mtm-ghl-member-portal-installer, an internal agent skill of Travis Houston. See LICENSE.md at the skill root.

# Capability Map: Who Can Change What

Checked against the HighLevel MCP operation registry on 2026-12-17. Look operations up with `search_operations` and `describe_operation` at the start of every run; names and fields change.

Three lanes:
- API lane: Claude through the HighLevel MCP. Works in any Claude surface where the connector is connected with the courses and media scopes.
- Browser lane: Claude in Chrome (or computer use) on the owner's computer, logged into GHL. Follows references/browser-lane.md.
- Person lane: the owner or a VA, following the playbook. Always available.

## Map

| Setting | Lane | Operation or place |
|---|---|---|
| Create the course product | API | create-course (title required) |
| Title, Settings description | API | update-course: title, description |
| Thumbnail | API | upload image (see Uploads), then update-course: posterImage |
| Logo, favicon | API | update-course: customizations.logoImage, customizations.favicon |
| Settings instructor heading, name, title, headshot | API | update-course: customizations.instructorHeading, instructorName, instructorTitle, instructorHeadshot |
| New comment privacy | API | update-course: commentPrivacy = instructorOnly |
| Module comments Hidden | API | list-categories, then update-category: commentPermission = hidden, one module per call |
| Hero background image | API (UNVERIFIED) or browser | read-modify-write of customizations.settings, see below |
| Apply theme MTM PORTAL v2 (Blue Sidebar) | Browser | Customize tab |
| Hero course title, short description, button text | Browser | theme editor Hero > Course Info (not in the API) |
| Theme sidebar instructor block | Browser | theme editor Sidebar > Instructor (not in the API) |
| Learning experience toggles, captions | Browser | Settings tab (not in the API) |
| Course tags | Browser | Settings tab (not in the API) |
| Credentials, community groups | Browser (check only) | tabs stay empty |
| Add product to an offer | API, owner yes per offer | update-offer: productIds (send the full list) |
| Give product to existing offer members | Person (owner clicks) | offer dialog; the API does not accept addProductToMembers |

## Hero Background Through the API (UNVERIFIED)

`customizations.settings` stores the hero image URL twice: `sections.hero.background.background` and the `.hero-image::before` rule inside `styles`. Only for a product whose settings already exist (theme applied):
1. Save the full current settings JSON to `backups/PRODUCTID-DATE.json` in the working folder.
2. Replace the old URL with the new one in exactly those two places. Change nothing else.
3. update-course with `customizations.settings` set to the edited object.
4. Read back with get-course and compare: only those two strings differ from the backup.
5. Ask the owner to open the product preview. If it looks wrong, restore the backup with update-course.
Until the first live run proves this, prefer the browser lane for the background.

A product with no settings (theme never applied) goes to the browser lane. Never copy another product's settings JSON to apply a theme.

## Uploads

- `scripts/upload_media.py` uploads one local image to GHL Media Storage with a Private Integration token from the environment variable `GHL_PIT` (scope medias.write) and prints the file URL. Behind an OWNER-GATE: it runs only with `--approved` after the owner's yes.
- The MCP operation upload-media-content needs the file as base64 inside the tool call. For anything bigger than a small icon, use the script or the person lane.
- Person lane: drag the files into Media Storage, then hand Claude the URLs.

## Write Rules

- Every write needs an idempotency key: product id plus field group plus date.
- Read the target again just before writing. If it changed since the change card, stop (Wet Paint Rule).
- Send only the fields on the approved card.
- Read back after writing and report each field as MATCH or MISMATCH.
- Write permission is only confirmed by the first real write. A 401 or 403 means the connection lacks courses.write or medias.write: stop and tell the owner which scope to add.
