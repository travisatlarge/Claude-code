# Run Report: mtm-cto-ghl-member-portal-builder

SKILL: mtm-cto-ghl-member-portal-builder (new)
VERSION: v1.0 (new)
SELF-CHECK: PASS (25 checks, 0 fail, 0 warn)
WARNINGS: none
LICENSE: Launchr universal student license in LICENSE.md, the License section and the frontmatter
THIRD-PARTY: none
REMOVED FOR SAFETY: none (written fresh for students; nothing carried from the internal installer: no location ids, no instructor strings, no course names, no upload script)
FILES: mtm-cto-ghl-member-portal-builder/, mtm-cto-ghl-member-portal-builder_v1.0.zip, mtm-cto-ghl-member-portal-builder_v1.0.skill
INSTALL: new. Claude Desktop and claude.ai: Settings, Capabilities, Skills, upload the ZIP (Claude Duet uses the skills on the same Claude account). Cowork: open the .skill file and click Save skill. Claude Code: move the skill folder into ~/.claude/skills/ or .claude/skills/.
DISTRIBUTION: new download; host it inside the member portal next to this skill's training
REMOVE AFTER INSTALL: none

MANUAL CHECKS
1. Student brand, voice, links and data: yes. Values, voice (Foundational Ecosystem files or a sample) and images all come from the member.
2. Examples synthetic: yes (Pilates Studio Profit Plan, a made-up yoga intake course).
3. Every change waits for the member's yes: yes, one course per yes; existing-member access, deletes and prices never done by Claude.
4. Triggers: setup and re-optimize phrases; content, funnels and workflows excluded.
5. Example: realistic, abridged.
6. Third-party: none bundled.
7. Original rebuild: not applicable.
8. Version: v1.0 first release.

MEMBER CHECK
Access code checked by scripts/check_access.py against a salted PBKDF2 hash. The code is not stored in any file. A skill is plain text, so anyone who edits it can remove the check: this stops casual sharing, not a determined copier. Changing the code means a new version (v1.1).
Needs code execution turned on in the member's Claude app. UNVERIFIED in Claude Duet.

OPEN ITEMS (CHECK)
- Owner posts the access code and this skill's training in the member portal at vip.maptomillions.com.
- Connector setup steps point to GoHighLevel's MCP guide; exact menus in each Claude app UNVERIFIED.
- Operation names are looked up live each run; the Claude-done steps have not had a live run on a member account yet.

NEXT: in a new chat as a member with no access to the owner's files:
- Install test: one skill of this name listed.
- Trigger test: fires on "set up my member portal in GoHighLevel", "re-optimize my course portal", "can Claude set up my GHL course"; does not fire on "build a funnel page", "write my lesson 3 script", "set up a GHL workflow".
- Functional test: a wrong code stops; the right code passes; one NEW run by hand; one RE-OPTIMIZE run with the connector on a test course.
