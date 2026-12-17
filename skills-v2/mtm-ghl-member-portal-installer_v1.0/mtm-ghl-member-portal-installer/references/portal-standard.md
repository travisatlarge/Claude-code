> © 2026 Launchr, Inc. Part of mtm-ghl-member-portal-installer, an internal agent skill of Travis Houston. See LICENSE.md at the skill root.

# The MTM Portal Standard

Source: the owner's portal walkthrough recorded 2026-12-16, checked against the reference build (the product the hub file names, by default "Book A Consult - Starter"). The hub file overrides any value here once the owner sets it.

## Contents
1. Fixed values
2. Image sizes
3. Settings tab
4. Comments, credentials, community groups, pricing
5. Theme (Customize tab)
6. Access
7. Open owner rulings

## 1. Fixed Values

| Item | Value | Where it lives |
|---|---|---|
| Theme | MTM PORTAL v2 (Blue Sidebar) | Customize tab, Current Theme |
| Instructor heading | Created by | Theme Sidebar > Instructor, and Settings instructor details |
| Instructor name | Travis & Joy Houston | same |
| Instructor title | Founders of Map To Millions | same |
| Instructor headshot | the same photo on every product | same |
| Hero button text | COMPLETE THE COURSE | Theme Hero > Course Info |
| New comment privacy | Instructor Only | Comments tab |
| Module comments | Hidden on every module | Comments tab, Comments by Module |

## 2. Image Sizes

| Image | Size | Made by |
|---|---|---|
| Course thumbnail | 1280 x 720 | `mtm-internal-course-thumbnail-designer` |
| Hero background | 1920 x 1161 | Canva template "GHL - BKG Header 1920x1161", one page per course |
| Logo | 640 x 640 | the MTM logo the reference build uses |
| Headshot | 100 x 100 | the photo the reference build uses |
| Favicon | 32 x 32 | the favicon the reference build uses |

## 3. Settings Tab

- Title: the public product name. See copy-rules.md.
- Description: the formula in copy-rules.md. GHL shows it on the course detail page, the checkout page and the library hover card ("About This Course").
- Course tags: Language, Difficulty and Topic stay unselected.
- Logo and favicon: copied from the reference build.
- Learning experience: auto-play next lesson ON, auto-play first lesson ON, auto-complete lessons ON. Auto-generated captions: see section 7.
- Advanced: untouched.

## 4. Comments, Credentials, Community Groups, Pricing

- Comments: All Modules, New Comment Privacy Instructor Only, every module Hidden.
- Credentials: none attached. "No credentials yet" is the passing state.
- Community Groups: none connected.
- Pricing: none. Products reach members through offers, not one-off sales.

## 5. Theme (Customize Tab)

- Current Theme reads MTM PORTAL v2 (Blue Sidebar) with the Active tag. If not: Browse Templates, My Templates, MTM PORTAL v2 (Blue Sidebar).
- Pages: Product. Layout > Background Image: this course's 1920 x 1161 header.
- Hero > Course Info: Course Title (the product title), Course Description (the short hero version, see copy-rules.md), Button Text COMPLETE THE COURSE. Button fill stays the theme orange.
- Sidebar > Instructor: Visibility Show, Headshot Show, heading, name and title from section 1.
- Pages: Lesson shows the same Created By block.
- Save Changes in the theme editor.

## 6. Access

Members reach a course only through offers. Never add contacts to a portal one by one. See offers-access.md.

## 7. Open Owner Rulings

These are marked CHECK until the owner rules and the hub file records the answer:
- Instructor strings: the theme sidebar uses "Created by / Travis & Joy Houston / Founders of Map To Millions"; the reference build's Settings instructor fields hold "Instructors / Travis and Joy Houston / Map To Millions". The standard above follows what members see (the theme). Ruling needed: both places identical, which strings.
- Ampersand: "Travis & Joy Houston" (theme) or "Travis and Joy Houston" (Settings).
- Auto-generated captions: the walkthrough said turn the learning experience on; the reference build has captions off.
- Theme mapping: the API stores templateId "NeoClassic" on products showing MTM PORTAL v2 (Blue Sidebar). UNVERIFIED that the id alone identifies the theme.
