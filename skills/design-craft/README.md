# Design Craft

**A design skill for AI coding agents.** Makes websites, landing pages, apps, software UI, dashboards,
maps and diagrams look *designed* rather than *generated*.

Assembled from the six best public design repos, with the repo links and install instructions for each
in [`REPOS.md`](REPOS.md). Everything is MIT licensed. Nothing was written from memory that the sources
do not support.

```
              ┌─────────────────────────────────────────────┐
              │  1.  GET A REFERENCE   →  a DESIGN.md        │  repo 3 / 5
              │  2.  OR HAVE ONE MADE  →  192 product types  │  repo 2
              │  3.  SET THE INTENSITY →  3 dials            │  repo 1 + 4
              │  4.  BUILD AGAINST IT  →  every page         │
              │  5.  ENFORCE IT        →  lint the render    │  repo 6
              └─────────────────────────────────────────────┘
```

---

## What is in the box

| Path | What it is | Source |
| --- | --- | --- |
| `SKILL.md` | **The skill.** Read this first. Routing table, the 16-rule Floor, the 8-step run, the stamp. | merged |
| `REPOS.md` | All six repos: every link, what each does, install commands, prompts to try, how they fit together | authored |
| `INSTALL.md` | Install for Claude Code, Cursor, Codex, Gemini CLI, or any plain agent | authored |
| `references/` | 24 reference files · 21 macrostructures · 4 genres · **50 theme specs with pictures** | Hallmark |
| `scripts/` | `sloplint.mjs` (the linter) · `theme.mjs` (deal/draw/scaffold/log) · `capture.mjs` · `imagegen.mjs` · `picture.mjs` · `refcheck.mjs` | Hallmark |
| `taste/` | Taste Skill: the skill, 11 references (4,577 lines), 6 researched libraries, scripts and assets | Taste Skill |
| `system/` | UI/UX Pro Max: 12 catalogs (1,000+ rows), 22 stack files, `search.py` | UI/UX Pro Max |
| `design-md/` | `DESIGN.md` blueprint, the 68-system index, 4 generators | Awesome Claude Design + DESIGN.md for Chrome |
| `maps-diagrams/` | `MAPS.md` · `DIAGRAMS.md` · `DATA-VIZ.md` — the modules the source repos were missing | authored |
| `image-prompts/IMAGE-PROMPTS.txt` | **A plain-text prompt library for ChatGPT, Gemini, Midjourney, Flux, Ideogram, SDXL.** Copy-paste, no setup | authored |
| `LICENSE-*.txt` | The upstream MIT licenses | upstream |

**Size:** ~11 MB, ~370 files, ~20,000 lines of design instruction.

---

## Quick start

### 1. Install the skill

See [`INSTALL.md`](INSTALL.md). The short version for Claude Code:

```bash
cp -r design-craft ~/.claude/skills/design-craft
```

Then ask for a page. The skill turns on by itself.

### 2. Build something

```
Build a landing page for a wood-fired bakery in Peshawar. Show me the plan before you code.
```

The skill replies with a **Picks block** — the shape, the theme, the hero posture, the signature, the
sections, the material, and what is absent. That is your redirect window. Then it builds the hero
first, lints it in a real browser, and reports:

```
Floor 0 FAIL · Reflex 2 (1 waived: 47b) · finish-review: subagent, 3 resolved
```

### 3. Lock the system (optional, recommended)

If the project will have more than one screen:

```
lock the system
```

You get a `DESIGN.md`. Every later page reads it and stays on-system.

### 4. Generate the images

Open `image-prompts/IMAGE-PROMPTS.txt`. Copy the block that matches the job. Fill every bracket.

---

## The idea in one paragraph

A model asked to design produces the average of every page it has seen: a centred headline, a small
label above it, three icon cards, a soft gradient. Nothing is *wrong* and nothing was *decided*.
Design Craft replaces the average with decisions, in four layers. **The Floor** — 16 non-waivable rules
and ~90 machine-checked gates, so correctness is not a matter of taste. **The Direction** — a theme and
a page shape dealt from a library distilled from 247 real gallery sites, so consecutive builds do not
converge. **The System** — 192 product types matched to a style, palette and pairing, so colours and
fonts are chosen with a reason. **The Lock** — one `DESIGN.md` that holds every future screen on-system.
And then it looks at what it made, in a real browser, in fresh context, and fixes it.

---

## The Floor — the 16 rules nothing overrides

1. Every colour and font goes through a token. No literals past the token block.
2. Never `transition: all`. Never animate `width`, `height`, `top`, `left`.
3. Never one italic word inside a roman heading.
4. `overflow-x: clip` on `html` and `body`. Never `hidden`, never `100vw`.
5. Image grid tracks use `minmax(0, 1fr)`; display heads get `overflow-wrap: break-word`.
6. Every interactive element has `:focus-visible`, instantly.
7. Every animation has a `prefers-reduced-motion` fallback; content is visible with scripting off.
8. Never an invented metric, testimonial, logo wall or case-study count.
9. Never an eyebrow. Never a label in tracked capitals or small caps.
10. Never middle-dot meta strings, arrows glued to link text, or decorative status dots.
11. Never a purple-to-blue gradient, a card inside a card, an emoji as an icon, a drawn browser window.
12. The hero's headline, one sentence and primary action all fit at 1280 × 800.
13. About 80 words on any one screen.
14. The container is capped and centred. At 1920 the gutters grow, the measure does not.
15. Line 1 of the CSS is the stamp.
16. Run `sloplint.mjs --render` before handing back. Fix every FAIL.

Above the Floor: **Reflex** (waivable with a real reason, on the record), **Finish** (answered, never
blocking), **Ledger** (bookkeeping). Full detail in `references/gates.md`.

---

## What it refuses to do

- Invent a number, quote, logo or testimonial. Absent is a valid state.
- Claim a check passed that did not run. **A fabricated pass is itself slop.**
- Build a fake product screenshot when the real product can be captured.
- Fill a thin hero with more copy instead of more scale or a better picture.
- Let a form print "Sent" with no request behind it.
- Answer a missing fact with decoration text.
- Ship with an open FAIL or an open REFLEX.

---

## Where the files came from

| Repo | Stars | Licence | Contributed |
| --- | --: | --- | --- |
| [Nutlope/hallmark](https://github.com/nutlope/hallmark) | 46,227 | MIT | the Floor, the gates, the references, the scripts |
| [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) | 108,965 | MIT | direction library, the three dials, motion, app screens |
| [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | 144,417 | MIT | the design-system catalog, stack recipes |
| [VoltAgent/awesome-claude-design](https://github.com/VoltAgent/awesome-claude-design) | 4,312 | MIT | the 68-system `DESIGN.md` index |
| [bergside/design-md-chrome](https://github.com/bergside/design-md-chrome) | 3,117 | MIT | `DESIGN.md` extraction and the skill blueprint |

Star counts as of 3 November 2026. Each repo keeps its own licence; see `LICENSE-*.txt`.

### What was added

- `SKILL.md` — one merged skill with a routing table, so an agent knows which of ~370 files to open for
  which job, instead of loading all of them.
- `maps-diagrams/` — MAPS, DIAGRAMS and DATA-VIZ. None of the six repos covered maps or diagrams as a
  first-class medium; Hallmark only framed them as a page shape.
- `image-prompts/IMAGE-PROMPTS.txt` — a model-by-model prompt library. The repos generate images
  programmatically; none of them told a human how to prompt ChatGPT or Gemini well.
- `REPOS.md` — the article's five repos, resolved to working links with verified metadata.

---

## Requirements

| | |
| --- | --- |
| **Node** | 22+ for the linter and theme scripts. Optional — the skill degrades honestly without it. |
| **Python** | 3 for `system/scripts/search.py`. Optional — the catalogs are plain CSV. |
| **Browser** | Chrome, Edge or Chromium, for the render tier of the linter. Optional. |
| **API key** | `TOGETHER_API_KEY`, only if you want generated stills. |
| **Network** | Only for `theme.mjs photos` and `capture.mjs`. The skill itself is offline. |

Nothing is installed by running this skill. No dependencies, no build step.

---

## Licence

The wrapper, `SKILL.md`, `README.md`, `REPOS.md`, `INSTALL.md`, `maps-diagrams/` and
`image-prompts/` are released under MIT. Each vendored component keeps its own MIT licence in
`LICENSE-*.txt` at the root. Attribution is in `REPOS.md`.
