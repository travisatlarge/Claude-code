> © 2026 Launchr, Inc. Part of mtm-cto-ghl-member-portal-builder. See LICENSE.md at the skill root.

# Lesson Posts: Format, Update and Add

For a portal that is already set up. Each run handles one lesson post: a new lesson, an update to an existing one, or a clean-up of an old one. The look comes from the member's portal standard, so every lesson matches the portal.

This is formatting and posting, not writing a course. The words come from the member: their existing post, their notes, their draft, their updates. Nothing is invented.

## Inputs

| Input | Needed | If missing |
|---|---|---|
| The lesson text: post HTML copied from GoHighLevel (existing lesson), or the member's draft or notes (new lesson) | Yes | Ask for it in one line |
| Updates, outdated lines, new links | No | Clarity and style pass only |
| Course, module and lesson title | No | Read from the HTML or ask when Claude will post it |
| Brand colors | No | From the portal standard; else the defaults |

With the connector on, Claude can read an existing lesson's post itself: look up the course, the module and the lesson, then read its description.

## Steps

1. **Inventory.** Save the source to `original.html` in the working folder (a new lesson from plain text: wrap each paragraph in `p` tags first). Run `python3 scripts/build_post.py inventory original.html`. Checkpoint: every link, image, embed and table is known.
2. **Outline.** Load `lesson-structure.md`. Write the learner's job in one sentence, pick at most two primary actions for buttons, and list the h2s in the order the learner needs them, each named for what the learner does or gets. Load `lesson-worked-example.md` before the first build of a session. Checkpoint: every h2 maps to content in the source or the member's updates.
3. **Apply the member's changes.** Load `lesson-rewrite-rules.md`. Apply every update exactly. Sort every other change into clean fix, factual doubt or structure. Doubts stay unchanged and become flags. Checkpoint: each request has one change-log line.
4. **Rewrite for reading.** Plain words, short paragraphs, one idea per list item, verb-first steps, descriptive link text, the member's voice (copy-and-voice.md). Keep disclaimers, quotes and copy-exact prompts word for word. Checkpoint: nothing invented.
5. **Write the source markup.** Load `lesson-style-system.md`. Write `source.html` with the component vocabulary only, using `lesson-example-source.html` as the pattern. Write `pack.json` (pattern: `lesson-example-pack.json`) and `brand.json` from the portal standard's colors. Checkpoint: no h1, no tables, no hand-written styles.
6. **Build and check.** Run:
   ```bash
   python3 scripts/build_post.py build source.html --original original.html --pack pack.json --brand brand.json --out OUTDIR --name YYYY-MM-DD-course-lesson
   ```
   Fix the source and rebuild until it prints PASS with zero WARN lines. A removed-link warning is fixed by restoring the link or logging why it changed. Fix the source, never the check. Checkpoint: PASS, zero WARN.
7. **Render check (optional).** With Node and the playwright package: `node scripts/check_pack.js OUTDIR/NAME-paste-pack.html OUTDIR/NAME-post.html`. If it cannot run, say so in one line. Checkpoint: RENDER CHECK PASS, or the reason it did not run.
8. **Deliver and post.** Send the paste pack. Then ask: "Paste it yourself, or should I post it?"
   - By hand: copy the HTML, open the lesson in GoHighLevel, switch the description editor to its HTML or source view, replace everything, save.
   - Claude, existing lesson: show the lesson, the module and the change ("the post text is replaced with the new version"). On the member's yes, read the lesson again (stop if it changed since), update only its description, read it back.
   - Claude, new lesson: show the course, the module, the title, comments hidden (the portal standard) and the status draft. On the member's yes, create the lesson with those fields and the post text, read it back. The member adds the video and decides when to publish; publishing is its own yes.
   Checkpoint: the post is live in the lesson, or the member has the paste pack.
9. **Check it as a learner.** Ask the member to open the lesson in preview: the post reads well on a phone, the buttons and links work, any embed still plays. Checkpoint: the member confirmed, or the open items are listed.

## Many Lessons at Once

When the member wants a whole module or course restyled: list the lessons first, agree the order, then run the steps one lesson at a time, with a yes per lesson. Stop after 10 lessons in one run and give the list of what is left.

## Error Handling

| Situation | Do this |
|---|---|
| No lesson text | Ask for it in one line |
| Only a screenshot | Rebuild from the screenshot text, link nothing you cannot see, flag every missing link |
| The HTML is the whole page | Keep only the lesson post content, flag anything that looked like part of it |
| A member fix contradicts another line | Apply the fix; update the other line only if it is clearly the same fact, otherwise flag it |
| A link looks broken and no new one was given | Keep it and flag it |
| Build prints FAIL | Fix the source, then rebuild |
| BeautifulSoup missing | `pip install beautifulsoup4` (add `--break-system-packages` when pip requires it) |
| The connector has no lesson operation, or a permission error | The member pastes the post by hand; name the missing permission |
