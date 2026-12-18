> © 2026 Launchr, Inc. Part of mtm-cto-ghl-member-portal-builder. See LICENSE.md at the skill root.

# Style System and Component Vocabulary

Load this before writing lesson source markup. It covers why the post is built the way it is, every component you are allowed to use, and the exact style values the build script applies.

## Why inline styles

The GoHighLevel lesson editor is a rich-text editor. It keeps inline `style` attributes and strips classes, so any look that depends on a class disappears on save. Tables render tiny and break on phones. The build script exists so you never hand-write inline styles: you write clean source markup with a small class vocabulary, and `scripts/build_post.py` converts every component into inline-styled HTML the editor keeps.

Links are built as `a > strong > u > span(color)`. The editor keeps bold, underline, and span colors reliably, so this structure is what makes links look like links after paste.

## Component vocabulary

Use only these. Anything else is plain HTML (h2, h3, p, ul, ol, li, strong, a, img) and gets the standard styles.

| Component | Source markup | Use it for |
|---|---|---|
| Header image | `<p><img src="..." alt="..." width="620"></p>` | The lesson's title image. Always first. Keep src and alt exactly. |
| Lead | `<p><strong>One-sentence promise.</strong> One sentence on how.</p>` | The first paragraph after the image. Under 50 words. |
| Button | `<p><a data-btn href="URL">UPPERCASE ACTION</a></p>` | The one or two primary actions of the post (download, open, join, watch). Near the top. |
| Big link | `<p class="mtm-biglink"><a href="URL">Title</a><span>What it is and what to do with it.</span></p>` | One standout resource that deserves its own block. The span line is optional. |
| Link title | `<p class="mtm-linktitle"><a href="URL">Title</a></p>` followed by a `ul` | Each item in a series: replays, recordings, templates, each with its own bullets. |
| Prompt box | `<div class="mtm-prompt"><b>Label</b>Exact text</div>` | Words the learner types or says exactly. The label says what to do with it ("Type this in a new chat"). |
| Note box | `<div class="mtm-note"><p><strong>Lead.</strong> Detail.</p></div>` | Requirements, warnings, limits, compliance lines. One idea per box. |
| Check list | `<ul class="mtm-check"><li>...</li></ul>` | What to have before starting. Renders with an empty box in front of each item. |
| Section title | `<h2>` | Main sections. The first h2 gets a tighter top margin automatically. |
| Sub-section title | `<h3>` | Groups inside a section. Never use h3 without an h2 above it. |
| Labeled list | `<ul><li><strong>Label:</strong> detail</li></ul>` | Terms and meanings, "you say / Claude does" pairs, and every table you convert. |
| Steps | `<ol><li>Verb first. One action.</li></ol>` | Ordered actions. |

Never use: h1 (GHL shows the lesson title as the H1), tables, br chains, empty paragraphs, font tags, classes outside this vocabulary, inline styles you wrote by hand.

## Style values the build applies

Default colors: headings `#0b213f`, links `#1f9fe6`, buttons `#f86011`, body text `#1f2a3a`. The member's brand colors replace them through `--brand brand.json` (keys heading, link, button, text, each `#RRGGBB`), taken from their portal standard. In the table below, navy means the heading color, blue the link color, orange the button color. Font stack: `-apple-system,BlinkMacSystemFont,Roboto,Arial,sans-serif`.

| Element | Style |
|---|---|
| Wrapper | 18px, line-height 1.7, body color, max-width 800px, centered |
| H2 | 32px, weight 800, navy, 52px top margin, 3px `#e8edf3` rule underneath |
| H3 | 28px, weight 700, navy, 40px top margin |
| Paragraph | 18px, line-height 1.7, 22px bottom margin |
| List | 18px, 30px left padding, each item a 18px paragraph with 14px spacing |
| Check list | no bullets, each item starts with an empty box character |
| Bold | navy |
| Link | bold, underlined, blue, opens in a new tab |
| Big link | 28px weight 800 linked title, optional 18px grey `#44556a` line under it |
| Link title | 22px weight 800 linked title, 30px top margin |
| Button | orange block, 14px by 28px padding, white bold text, no underline |
| Prompt box | grey `#f5f7f8`, 5px blue left border, 13px uppercase blue label, 18px navy text |
| Note box | warm `#fff7f2`, 5px orange left border, 18px text |
| Image | height auto, given width, max-width 100%, 8px corners |

Sizes and spacing are fixed so every lesson reads the same. Colors come from brand.json.

## Converting a table

Each row becomes one list item. The first cell becomes the bold label, the remaining cells follow as plain text joined with a colon or period, in column order. When the header row carries meaning ("You say", "Claude does"), fold the header words into each item:

- Source row: `| New project: pricing-mistake | Organizes your clips and loads them |`
- Output item: `<li><strong>You say "New project: pricing-mistake."</strong> Claude organizes your clips and loads them.</li>`

## Writing link text

Link text names the destination: "Download the intake checklist", "Book your onboarding call", "Live training, March 3: Pricing your first offer". Never a raw URL, never "click here", never "link".
