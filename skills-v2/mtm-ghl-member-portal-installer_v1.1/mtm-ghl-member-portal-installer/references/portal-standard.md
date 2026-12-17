> © 2026 Launchr, Inc. Part of mtm-ghl-member-portal-installer, an internal agent skill of Travis Houston. See LICENSE.md at the skill root.

# The MTM Portal Standard

Source: the owner's portal walkthrough recorded 2026-12-16 and the owner's rulings of 2026-12-17. The hub file overrides any value here once the owner changes it.

## Contents
1. Fixed values
2. Image sizes and who makes them
3. Settings tab
4. Comments, credentials, community groups, pricing
5. Theme (Customize tab)
6. Access
7. Owner rulings (2026-12-17)

## 1. Fixed Values

The same strings go in both places: Settings instructor details (API) and the theme Sidebar > Instructor block (browser).

| Item | Value |
|---|---|
| Theme | MTM PORTAL v2 (Blue Sidebar) |
| Instructor heading | Created by |
| Instructor name | Travis & Joy Houston |
| Instructor title | Founders of Map To Millions |
| Instructor headshot | the same photo on every product (the reference build's) |
| Hero button text | COMPLETE THE COURSE |
| New comment privacy | Instructor Only (API value instructorOnly) |
| Module comments | Hidden on every module (API value hidden) |

## 2. Image Sizes and Who Makes Them

| Image | Size | Made by |
|---|---|---|
| Course thumbnail | 1280 x 720 | this skill, through `mtm-internal-course-thumbnail-designer` |
| Hero background | 1920 x 1161 | this skill: topic photo plus `scripts/compose_header.py` |
| Logo | 640 x 640 | reused from the reference build |
| Headshot | 100 x 100 | reused from the reference build |
| Favicon | 32 x 32 | reused from the reference build |

## 3. Settings Tab

- Title: the public product name. See copy-rules.md.
- Description: the long version, formula in copy-rules.md. Shows on the course detail page, the checkout page and the library hover card.
- Course tags: Language, Difficulty and Topic stay unselected.
- Logo and favicon: from the reference build.
- Learning experience: auto-play next lesson ON, auto-play first lesson ON, auto-complete lessons ON, show auto-generated captions ON (see ruling 3).
- Advanced: untouched.

## 4. Comments, Credentials, Community Groups, Pricing

- Comments: New Comment Privacy Instructor Only, every module Hidden.
- Credentials: none attached.
- Community Groups: none connected.
- Pricing: none. Products reach members through offers.

## 5. Theme (Customize Tab)

- Current Theme reads MTM PORTAL v2 (Blue Sidebar) with the Active tag.
- Layout > Background Image: this course's 1920 x 1161 header.
- Hero > Course Info: Course Title (the product title), Course Description (the short hero version), Button Text COMPLETE THE COURSE.
- Sidebar > Instructor: Show, Headshot Show, the strings from section 1.
- Pages: Lesson shows the same block. Save Changes.

## 6. Access

Members reach a course only through offers. See offers-access.md.

## 7. Owner Rulings (2026-12-17)

1. Instructor strings: the theme wording in both places: "Created by", "Travis & Joy Houston", "Founders of Map To Millions".
2. Ampersand: "&", never "and".
3. Captions: captions are generated for every lesson video, but they do not show on screen by default; a member turns them on if they want them. The toggle "Show auto-generated captions" goes ON. Then check one lesson in member preview: captions must start off with a captions (CC) button available. UNVERIFIED how GHL behaves with the toggle ON; if captions show by default, set the toggle back and report CHECK to the owner.
4. The skill writes both descriptions (Settings long, hero short) and produces every course thumbnail and hero background.
