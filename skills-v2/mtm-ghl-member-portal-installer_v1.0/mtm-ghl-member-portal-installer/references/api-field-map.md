> © 2026 Launchr, Inc. Part of mtm-ghl-member-portal-installer, an internal agent skill of Travis Houston. See LICENSE.md at the skill root.

# API Field Map

The HighLevel MCP exposes the Courses API. Look operations up with `search_operations` and `describe_operation` before the first call of a run; operation names and fields can change.

## Read Operations (R, no approval)

| Operation | Use |
|---|---|
| list-courses | Every course product with its settings and customizations. Save the raw result to a file for `audit_portals.py`. |
| get-course | One product, before writing a change card and again before applying it. |
| list-offers, get-offer | Which offers include which products. |
| list-lessons | Lesson count and module names, for the description and the hero copy. |

## Write Operation (behind the Approval Step)

`update-course` (PUT courses/products/{productId}). The operation itself requires approval and an idempotency key. One product per call, one call per owner yes.

| UI field | API field | Writable here |
|---|---|---|
| Settings > Title | title | Yes, after the owner approves the copy |
| Settings > Description | description | Yes, after the owner approves the copy |
| Settings > Course thumbnail | posterImage | Yes, an image URL already in the GHL media library |
| Settings > Logo | customizations.logoImage | Yes |
| Settings > Favicon | customizations.favicon | Yes |
| Settings > Instructor heading, name, title, headshot | customizations.instructorHeading, instructorName, instructorTitle, instructorHeadshot | Yes |
| Comments > New Comment Privacy | commentPrivacy (enum: public, instructorOnly, publicAndInstructor) | Yes. UI "Instructor Only" is instructorOnly. |
| Theme, hero copy, button text, sidebar instructor block, backgrounds | customizations.templateId, customizations.settings, customizations.lessonSettings | No. UI only. |
| Module comment visibility (Hidden) | not exposed | No. UI only. |
| Learning experience toggles | not confirmed in the API | No. UI only. |
| Offers: add product, give to existing members | update-offer | No. Owner only. See offers-access.md. |

## Why the Theme Is UI Only

`customizations.settings` holds the whole theme as CSS text plus section JSON (hero background URL inside `.hero-image::before`, page background inside `.productRoot::before`, colors, fonts). A partial write can break the portal for every member. The skill reads it to check the hero background and never writes it. Theme work goes on the UI checklist.

## Reading Rules

- `heroImage` is empty on every product audited 2026-12-17. The hero background lives in `customizations.settings`.
- An update replaces the fields it sends. Send only the fields on the approved change card, with every other value untouched.
- Before an update, read the product again with get-course. If any field on the card changed since the audit, stop and redo the card (Wet Paint Rule).
