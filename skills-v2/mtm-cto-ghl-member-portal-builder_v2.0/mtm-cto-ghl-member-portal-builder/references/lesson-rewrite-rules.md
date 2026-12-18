> © 2026 Launchr, Inc. Part of mtm-cto-ghl-member-portal-builder. See LICENSE.md at the skill root.

# Rewrite Rules

Load this before changing any words in a lesson post. These rules decide what you may change, what you must keep, and what you flag.

## Never invent

No new facts, numbers, prices, dates, names, links, steps, results, testimonials, or promises. If the post needs something it does not have (a download with no link, a step that references a missing file), write around it and put it in the flags. Never insert a placeholder such as `[LINK]` or `#`. The build fails on any link that is not a real URL.

## Change levels

| Level | What it covers | Do this | Log it under |
|---|---|---|---|
| Member updates | New content, outdated lines the member names, new or changed links | Apply exactly as given | Your changes |
| Clean fixes | Typos, grammar, broken formatting, duplicated lines, stray characters, a name or link the post contradicts elsewhere when the post itself marks which one is current (an UPDATED button, the newer course path) | Fix it. For a changed link, also ask the member to confirm it | Also fixed while I was in there |
| Factual doubts | A claim that looks outdated, two lines that disagree, a link that looks wrong, a reference to something not on the page | Do not change it. Keep the original wording | Calls for you (flags) |
| Structure | Section order, new section names, components chosen | Do it, since restructuring is the job | Structure |

Every member request appears in the change log as one line: what it said before, what it says now, in plain words.

## Links

Keep every link from the original unless the member changes it. The build compares the original and new link sets and warns on any removal that the change log does not mention. A link that moves from a raw URL to a descriptive title is the same link and needs no log line.

## Words

- Write to the learner as "you". Keep the course creator (the member) speaking as "I" wherever the original does, in the member's voice (copy-and-voice.md).
- Plain words, short sentences, one idea per sentence. A first-week learner should follow every line.
- Lead with the action or the payoff, then the reason.
- No em-dashes or en-dashes. Use periods, colons, or parentheses. No arrow characters; write the word ("then", "to").
- No buzzwords: game-changer, move the needle, synergy, deep dive, unpack, effortless, leverage as a verb, level up, take it to the next level.
- No emojis in headings.
- No price claims unless the source states them or the member confirms them.
- Product and tool names exactly as their makers write them (Claude, GoHighLevel, Canva).

## Keep verbatim

- Health, medical, legal, financial, and earnings disclaimers. Move them into a note box if useful, never reword them.
- Quotes and testimonials.
- Anything the member marks as exact copy.
- Prompts and commands the learner copies (fix only obvious typos, and log them).

## Strip from the pasted HTML

Every class and data attribute, the old editor's inline styles, empty paragraphs, br chains, nbsp runs, font tags, spans that carry no meaning, wrapper divs, comments, and any tracking or script tags. Keep image src and alt, video embeds, and every href.

## Embeds

Keep video and audio embeds where they belong in the flow and leave their markup untouched. Add a flag asking the member to check the embed after paste, since the editor may treat iframes differently.

## Flags

Write flags as questions the member can answer in a few words: "Start with the filmed course above: keep it, link it, or cut it?" One line each. When there is nothing to flag, leave the flags list empty; never invent a concern to fill it.
