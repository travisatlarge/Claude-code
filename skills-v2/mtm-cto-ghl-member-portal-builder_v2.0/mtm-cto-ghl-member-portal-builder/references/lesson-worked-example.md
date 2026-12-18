> © 2026 Launchr, Inc. Part of mtm-cto-ghl-member-portal-builder. See LICENSE.md at the skill root.

# Worked Example: a Booking Calendar Lesson

A made-up lesson that shows the whole method. Load it before the first lesson build of a session. The source markup is `lesson-example-source.html` and its change log is `lesson-example-pack.json`. Building them must print PASS, so they double as the test for `scripts/build_post.py`.

## The request

A member pasted the lesson HTML for "Set up your booking calendar" in their course "Studio Client System", plus a new testing section and one fix (the buffer is now 15 minutes).

## Inventory found

One header image. One download link. One settings table. Two raw links. Em-dashes.

## Decisions

- **Learner's job:** set up one calendar, connect the intake form, test a booking.
- **Post kind:** action or assignment lesson.
- **Buttons:** one, the setup checklist. Every other link stays inside its section.
- **Sections, named for the learner's job:** What you will have when you finish, Set it up once, Test it as a client, Where this breaks, Your resources.
- **Components:** check list for what you need, note box for the time zone warning, steps for setup, a bold "You'll know it worked when:" line, prompt box for the test booking name, labeled list for troubleshooting, big link for the one standout resource.
- **Table:** became a labeled list.
- **Flag:** the post points at Lesson 2 for the form; the member confirms it is still there.

## Build

```bash
python3 scripts/build_post.py build references/lesson-example-source.html --pack references/lesson-example-pack.json --out OUTDIR --name example-booking-calendar
```

It prints a QA line ending in PASS.

## What makes it work

The structure comes from what this lesson asks the learner to do. Another lesson in the same course (a replay, a concept lesson) looks like the same family and reads like a different post.
