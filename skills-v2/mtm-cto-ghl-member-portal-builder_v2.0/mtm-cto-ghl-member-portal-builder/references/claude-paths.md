> © 2026 Launchr, Inc. Part of mtm-cto-ghl-member-portal-builder. See LICENSE.md at the skill root.

# How Claude Does a Step

Three paths. Every step in portal-steps.md says which one it needs.
- Connector: Claude changes the course through the HighLevel connector.
- Browser: Claude clicks in the member's own browser, logged into GoHighLevel, while the member watches (Claude in Chrome, or the browser in Claude Duet).
- By hand: the member clicks, Claude guides. Always available.

When a path is missing, that step falls back to the next one, and Claude says so in one line.

## Connect the HighLevel Connector

GoHighLevel's own guide: [Set up the HighLevel MCP server](https://help.gohighlevel.com/support/solutions/articles/155000005741-how-to-setup-and-use-the-highlevel-mcp-server). It uses a Private Integration token: [Private Integrations and their scopes](https://help.gohighlevel.com/support/solutions/articles/155000003054-private-integrations-everything-you-need-to-know).

Walk the member through it:
1. In GoHighLevel, create a Private Integration in the sub-account that holds the courses. Give it the course, media and offer permissions the guide lists (read and write).
2. The member copies the token into the connector setup only. Never ask them to paste it into the chat, and never repeat it.
3. Add the connector in the member's Claude app, following GoHighLevel's guide for that app (in Claude Code it is added as an MCP server). Menus differ between apps and change often: if the member cannot find the place, ask what they see and help from there. Never guess a menu.
4. Start a new chat and run this skill again. Ask the member to confirm the HighLevel tools now show; if they do not, the connector steps go by hand.

Not ready to connect? Every connector step works by hand.

## What the Connector Can and Cannot Reach

Look the operations up at the start of each run (the connector's search or list of tools). Names change; never guess one. Typical course operations: list and get courses, create a course, update a course, list modules (categories) and update a module, list, create and update lessons, list and get offers, update an offer.

| Setting | Path |
|---|---|
| Create the course, title, Settings description | Connector |
| Thumbnail, logo, favicon, instructor headshot (Media Storage addresses) | Connector |
| Settings instructor heading, name, title | Connector |
| New comment privacy, module comments hidden | Connector, one module per change |
| Add a course to an offer for future buyers | Connector, member's yes per offer |
| Lesson post text (replace an existing lesson's post) | Connector, member's yes per lesson |
| New lesson (title, module, post text, comments hidden, draft) | Connector, member's yes per lesson |
| Lesson video, publishing a lesson | By hand, or the connector on its own yes |
| Course tags, learning toggles, captions | Browser or by hand |
| Theme, banner title, short description, button, sidebar instructor block | Browser or by hand |
| Upload images to Media Storage | By hand: the member drags the files in and pastes the addresses |
| Give a course to existing offer members | By hand, the member only |

If the connector has no operation for a setting, that setting goes to the browser or by hand.

## Change Rules (connector)

1. Show the change first: the course (and lesson), each field, its current value and its new value. Wait for the member's yes. One course or one lesson per yes.
2. Read the course again just before the change. If anything on the list changed since you showed it, stop and show the new list.
3. Send only the fields the member approved. Never copy another course's theme settings.
4. Read the course back after the change and report each field as matched or not.
5. A permission error means the token lacks a permission: name it and send the member back to the Private Integration.
6. Never delete, archive or duplicate a course, module, lesson or offer. Never change a price, payment setting or coupon. Never enroll or remove a contact.

## Browser Rules

1. One course at a time. Say the course name first.
2. Stop before every Save, Save Changes, Apply or Publish. Show what changed and wait for the member's yes.
3. If the screen does not match the step, stop and describe what is on screen. Do not guess.
4. Never type a password, code or payment detail. If GoHighLevel asks for a login, stop and hand it to the member.
5. Never click "Give this product to existing offer members". Stop there and hand it to the member.

## Offers

Ask one question first: "Should people already in this offer get this course too?"
- Yes: the member does the whole add in GoHighLevel (portal-steps.md, Step 11), because only that screen shows the existing-members choice.
- No, future buyers only: read the offer, show the member its current course list plus the new one and this sentence: "This reaches future buyers of the offer. People already in the offer do not get it." On their yes, update the offer with the full current list plus the new course. Never drop a course from the list. Read back: every earlier course and the new one are listed.

Never remove a course from an offer to make the existing-members dialog appear: removing it takes the course away from every member of that offer.
