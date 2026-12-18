# Run Report: mtm-cto-ghl-member-portal-builder

SKILL: mtm-cto-ghl-member-portal-builder (rebuild: post formatter merged in)
VERSION: v2.0 (was v1.0)
SELF-CHECK: PASS (25 checks, 0 fail, 0 warn)
WARNINGS: none
LICENSE: Launchr universal student license in LICENSE.md, the License section and the frontmatter
THIRD-PARTY: none bundled. build_post.py needs BeautifulSoup (installed with pip on the member's machine); check_pack.js optionally uses Node and Playwright. Neither ships in the package.
REMOVED FOR SAFETY: none
REMOVED AS OWNER-SPECIFIC (from the formatter): the Envato affiliate link rule, the write-like-travis voice, the real Editless lesson example (Facebook group links, a Drive download). Replaced by the member's voice and a made-up booking calendar lesson.
FILES: mtm-cto-ghl-member-portal-builder/, mtm-cto-ghl-member-portal-builder_v2.0.zip, mtm-cto-ghl-member-portal-builder_v2.0.skill
INSTALL: same name as v1.0, so a member's upload replaces their installed copy
DISTRIBUTION: replace the v1.0 download at its existing link
REMOVE AFTER INSTALL: mtm-ghl-member-portal-post-formatter-v2 (now inside this skill)

WHAT CHANGED
- New LESSON mode (references/lesson-workflow.md): format, update and add lesson posts, many lessons at once (10 per run).
- Claude can post a lesson: update-lesson (description) and create-lesson (title, module, post text, comments hidden, draft) on the member's yes. Operations checked in the HighLevel connector registry on 2026-12-18; no live write made.
- build_post.py: new --brand brand.json for the member's colors. Default output is byte for byte the same as the formatter v2 (tested on the formatter's own example).
- Words: "the member" runs the skill, "learners" take the course.

TESTS RUN
- Access check: right code passes, wrong code fails.
- Lesson example builds: QA PASS (5 H2s, 309 words, 2 links). Render check PASS: no sideways scroll at 390 and 1280, copy exact.
- Brand colors applied; a bad color keeps the default with a note.

OPEN ITEMS (CHECK)
- Whether GoHighLevel's lesson description field keeps the inline styles when set through the connector the same way the editor does: UNVERIFIED until one live post.
- Claude-done steps not yet run on a member account.
- Code execution in Claude Duet: UNVERIFIED.

NEXT: in a new chat as a member:
- Install test: v2.0 replaces v1.0; remove the old post formatter skill.
- Trigger test: fires on "set up my member portal", "format this lesson post", "add a new lesson to my course"; not on "build a funnel page", "write my course curriculum", "set up a GHL workflow".
- Functional test: one SETUP run by hand, one LESSON run that posts to a test lesson with the connector.
