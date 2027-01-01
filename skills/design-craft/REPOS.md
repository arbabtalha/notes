# THE SIX REPOS

Every link from **"5 Free Repos That Give Claude Real Design Skills"** (Claude Code Club), plus
Hallmark, which this skill is built on. Star counts read from the GitHub API on **3 November 2026**.
All six are **MIT licensed**.

> Source page: <https://www.claudecodeclub.ai/free-resources/5-free-repos-claude-design-skills>
> Short link you gave: <https://tinyurl.com/y7m52a5y> → a Notion mirror of the same page.

---

## AT A GLANCE

| # | Repo | Stars | One line | In this package |
| :-: | --- | --: | --- | --- |
| 1 | [**Taste Skill**](https://github.com/Leonxlnx/taste-skill) | 108,965 | Art direction and a real-browser inspector instead of generic AI pages | `taste/` |
| 2 | [**UI/UX Pro Max**](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | 144,417 | A full design system chosen for your product type, from a 1,000-row catalog | `system/` |
| 3 | [**Awesome Claude Design**](https://github.com/VoltAgent/awesome-claude-design) | 4,312 | 68 ready-made `DESIGN.md` files modelled on real brands | `design-md/DESIGN-MD-COLLECTION.md` |
| 4 | [**Motion Presets**](https://github.com/Leonxlnx/taste-skill) | — | 18 researched motion recipes. **Not a separate repo** — it lives inside Taste Skill | `taste/library/motions.json` |
| 5 | [**DESIGN.md for Chrome**](https://github.com/bergside/design-md-chrome) | 3,117 | Copies the design system off any site into a `DESIGN.md` | `design-md/` |
| 6 | [**Hallmark**](https://github.com/nutlope/hallmark) | 46,227 | Anti-AI-slop design skill with 90+ machine-checked gates | `references/` + `scripts/` |

**If you install only one, start with UI/UX Pro Max.** A design system on day one is the single
biggest upgrade. Add Taste Skill when you want personality and motion. Add Hallmark when you want the
rules *enforced*.

---

## 1 · TASTE SKILL — *kill the AI look*

**`https://github.com/Leonxlnx/taste-skill`** · 108,965 ★ · MIT · updated 3 Nov 2026

> Agent skills that give coding agents taste: art direction, reference images and a browser check
> instead of generic AI pages.

**What it does for you.** One main skill with **three 1-to-10 dials** (layout variance, motion,
density), plus add-on skills for a fixed look: soft and premium, minimalist, brutalist, and one for
redesigning a site you already have. It deals directions from a library distilled from **247 curated
gallery sites** (One Page Love, Awwwards Sites of the Day) and then *looks at what it made* —
screenshots at three widths, a juror's rubric, fix, look again.

**Who it is for.** Anyone building a landing page, portfolio or product site who is tired of the
default AI look. **Skip it** if you already have a strict brand system — hand that over as a
`DESIGN.md` instead (repos 3 and 5).

### Install

Paste this into Claude Code and say *install this*:

```
https://github.com/Leonxlnx/taste-skill
```

Or by hand:

```bash
npx skills add https://github.com/Leonxlnx/taste-skill
```

### Prompt to try

```
Use the taste skill to build a landing page for [your offer].
Set DESIGN_VARIANCE to 6, MOTION_INTENSITY to 3 and VISUAL_DENSITY to 3.
Before you write code, list the three choices on the page most likely to look AI-made
and what you'll do instead.
```

### The three dials

| Dial | 1 | 5 | 10 |
| --- | --- | --- | --- |
| `DESIGN_VARIANCE` | safe, symmetrical, conventional | one deliberate asymmetry per screen | broken grid, type as architecture |
| `MOTION_INTENSITY` | static | entrances and feedback only | cinematic scroll scenes, GSAP ScrollTrigger |
| `VISUAL_DENSITY` | airy, one idea per screen | balanced | dense, information-rich, tiles and tables |

### What is in `taste/`

```
taste/
├── TASTE-SKILL.md            the skill itself
├── references/               app-screens (1,199 lines) · motion (980) · imagery (791)
│                             research · layout · copy · critique · type · colour · tells · scenes
├── library/                  directions.json (20) · type.json (44) · palettes.json (56)
│                             sections.json (185) · motions.json (18) · photos.json
├── assets/                   base.css + charts.js + scenes stage
└── scripts/                  draw.mjs · inspect.mjs · lint.mjs · assets.mjs
```

---

## 2 · UI/UX PRO MAX — *pick a real design system*

**`https://github.com/nextlevelbuilder/ui-ux-pro-max-skill`** · 144,417 ★ · MIT · updated 2 Nov 2026

> An AI skill that provides design intelligence for building professional UI/UX across multiple
> platforms.

**What it does for you.** Before a line of code is written it searches its own library and hands back
a **complete design system for your kind of product**: it matches your product to one of **192 product
types**, then picks from **79 UI styles, 192 colour palettes, 74 font pairings and 34 landing page
layouts**. You get colours, fonts, page structure, effects, **a list of things to avoid**, and a
checklist to run before you ship. It also covers **22 tech stacks**, from plain HTML to React, SwiftUI
and Flutter.

**Who it is for.** People who do not know which fonts or colours fit their business and want the agent
to decide *with a reason*. **Skip it** if you already picked your look.

> The public repo is the free **Basic** version. The paid Premium adds logos and brand kits — you do
> not need it for a website.

### Install

```
https://github.com/nextlevelbuilder/ui-ux-pro-max-skill
```

Or by hand. **The search script needs Python 3 on your machine.**

```bash
/plugin marketplace add nextlevelbuilder/ui-ux-pro-max-skill
/plugin install ui-ux-pro-max@ui-ux-pro-max-skill
```

It turns on by itself when you ask for UI work, so you can just ask for the page.

### Prompt to try

```
Use ui-ux-pro-max to make a design system for [your business], a [type of business]
for [who your customers are]. Show me the style, colors, fonts, page layout and the
things to avoid. Wait for my OK, then save it as DESIGN.md and build the homepage
against it.
```

### What is in `system/`

```
system/
├── data/       styles (89) · colors (193) · typography (75) · products (193)
│               ui-reasoning (193) · ux-guidelines (120) · landing (35) · charts (26)
│               motion (18) · app-interface (33) · icons (106) · google-fonts (1,935)
│               react-performance (45) · catalog-summary.json
│   └── stacks/ react · nextjs · vue · svelte · astro · html-tailwind · shadcn
│               flutter · swiftui · jetpack-compose · laravel · angular · nuxtjs
│               threejs · wpf · uwp · winui · javafx · avalonia · react-native
│               uno · nuxt-ui            (22 stacks)
└── scripts/    search.py · core.py · design_system.py · reasoning_contract.py
```

The one command worth memorising — it generates a complete system, with the same three dials:

```bash
python3 system/scripts/search.py --design-system "a bakery in Peshawar" \
  --variance 6 --motion 3 --density 3
```

Or search one domain:

```bash
python3 system/scripts/search.py --domain product "bakery"
python3 system/scripts/search.py --domain color "warm"
python3 system/scripts/search.py --stack nextjs "form validation"
grep -i "bakery" system/data/products.csv      # no Python? plain CSV works
```

---

## 3 · AWESOME CLAUDE DESIGN — *start from 68 ready-made systems*

**`https://github.com/VoltAgent/awesome-claude-design`** · 4,312 ★ · MIT

> 68 ready-to-use design system inspirations in DESIGN.md format. Drop one in, scaffold a full UI in
> one shot.

**What it does for you.** You skip the blank page. **68 design systems in `DESIGN.md` format**, modelled
on how brands like Stripe, Linear, Vercel, Apple and Notion actually build their sites. Pick the design
system closest to the feel you want, hand the file over, and every screen stays on that system.

**The repo itself is only the list.** The `DESIGN.md` files live on [getdesign.md](https://getdesign.md/),
one page per design system.

### How to use one

Copy the repo URL into Claude Code and say **which design system you want**:

```
https://github.com/VoltAgent/awesome-claude-design
```

Or grab the file directly from `https://getdesign.md/<brand>/design-md` and drop it in the project root
as `DESIGN.md`.

### Two ways to feed it to Claude Design

**Option A — start from a design system.** Go to `claude.ai/design/#org` → **Create new design system**
→ on *Set up your design system*, upload the `DESIGN.md` under **Add assets**.

**Option B — start from a prototype.** Create a new prototype, attach the `DESIGN.md` in the chat, and
type: *"Create a design system from this DESIGN.md"*.

Either way you get back a starter package: a `README.md` with brand context and voice,
`colors_and_type.css` with CSS variables and a type scale, Google Fonts substitutes when the brand font
is proprietary, `preview/` cards for colours, type, spacing, components and brand, a working UI kit, and
a portable `SKILL.md`.

### What is in `design-md/`

```
design-md/
├── DESIGN-MD-COLLECTION.md    the full index of 68 systems with one-line descriptions
├── SKILL-BLUEPRINT.md         the canonical blueprint for authoring a design-system skill.md
├── generate-design-md.mjs     extract a DESIGN.md from a live page
├── generate-skill-md.mjs      turn a design system into a portable skill
├── normalize.mjs              normalise extracted values into tokens
└── validate.mjs               check a DESIGN.md for completeness
```

---

## 4 · MOTION PRESETS — *make your builds move*

**No separate repo.** The motion presets live **inside Taste Skill (repo 1)** — install that and you
have them. It gets its own step on the list because **motion is where most AI pages go wrong.**

**What you get.** The main skill's `MOTION_INTENSITY` dial from 1 (static) to 10 (cinematic), plus
**ready-made GSAP code** for scroll effects: sticky card stacks, sideways-scrolling sections,
staggered reveals. UI/UX Pro Max (repo 2) adds an effects line to each design system it makes.

**Where it is in this package:**

```
taste/library/motions.json      18 researched recipes (masked headline, shutter open, held stage…)
taste/references/motion.md      980 lines: budget, curves, durations, staggers, recipes, tells
taste/assets/                   the scenes stage and chart helpers
references/microinteractions.md  interaction states
```

**The numbers that matter**, measured off 99 Sites of the Day (Jul–Oct 2026):

| | |
| --- | --- |
| Hover colour | 200–300 ms |
| Small interface moves | 300–450 ms |
| Reveals and line rises | 600–1,000 ms |
| Picture openings and wipes | 1,100–1,600 ms |
| Character stagger | 20–40 ms |
| Line stagger | 75–120 ms |
| List item stagger | 50–100 ms |
| Curves | expo out `.16,1,.3,1` · cubic out · quint out |
| Reveal trigger | element top at 80–95% of viewport, **once** |
| Preloader | **none** — readable on the first frame, load over by 1.2 s |

**Banned:** the same fade-and-slide-up with the same timing on every block; motion that hides content
until a script runs; bounce and elastic easing; animating layout properties.

---

## 5 · DESIGN.md FOR CHROME — *copy any site's design system*

**`https://github.com/bergside/design-md-chrome`** · 3,117 ★ · MIT

> Chrome extension to extract styles from any website and generate DESIGN.md files and design skills
> for AI based on TypeUI.

**What it does for you.** Open a site you admire, click the extension, and it reads the computed styles,
spacing, type scale and component patterns off the live page and emits a **`DESIGN.md`** — plus a
portable **design skill** from the same data. That is how you turn *"I want it to feel like that"* into
a file an agent can actually obey.

### Use it

1. Load `design-md/` as an unpacked extension (or install from the store).
2. Visit the site you love.
3. Click the extension → it generates the `DESIGN.md`.
4. Save it in your project root as `DESIGN.md`.

### Prompt to try after you have the file

```
Read DESIGN.md. Build every page against it. Where the file does not cover a case,
infer from its rationale and tell me what you inferred.
```

### What is in `design-md/`

`generate-design-md.mjs` · `generate-skill-md.mjs` · `normalize.mjs` · `validate.mjs` ·
`SKILL-BLUEPRINT.md` — plus the browser-side pieces stay in the upstream repo.

---

## 6 · HALLMARK — *enforce the rules*

**`https://github.com/nutlope/hallmark`** · 46,227 ★ · MIT · updated 29 Oct 2026

> Anti-AI-slop design skill for Claude Code, Cursor, and Codex.

**Why it is here.** The five repos above give an agent *taste*, *a system*, *a starting point* and
*reference*. None of them **checks the output**. Hallmark is the floor: 16 non-waivable rules, ~90
gates, and a linter that reads the rendered page. Design Craft is Hallmark's engine with the other
four welded on.

### Install

```
https://github.com/nutlope/hallmark
```

Then `/plugin marketplace add nutlope/hallmark` and install the skill, or copy `references/` and
`scripts/` into your skills folder.

### Verbs

- `/hallmark <prompt>` — build something new.
- `/hallmark redesign <path>` — full redesign, keeping content and wiring.
- `/hallmark audit <path>` — a report, no changes.

### What is in `references/` and `scripts/`

```
references/
├── gates.md            243 lines — every gate, tiered Floor / Reflex / Finish / Ledger
├── craft.md            116   type, colour, spacing, motion, opening a section, slots
├── layout.md           104   the grid, the measures, six hero postures
├── anatomy.md                what each category of page actually contains
├── imagery.md                photographs, captures, slots, credits, the photo wall
├── patterns.md         202   eight control states, slots, missing facts, one reveal
├── direction.md              the custom run, when no theme is dealt
├── design-md.md              how to lock the system
├── brand-truth.md            real brands, never from memory
├── comp.md                   composing in pixels before composing in CSS
├── macrostructures.md + 21 macrostructures/   the page shapes
├── genres/                   4 genres: atmospheric · editorial · modern-minimal · playful
└── themes/                   50 theme specs, each with its .jpg picture

scripts/
├── sloplint.mjs        the linter — implements every M gate
├── theme.mjs           deal · draw · scaffold · photos · log
├── capture.mjs         screenshot a real URL or running app
├── imagegen.mjs        generate a still (Together AI)
├── picture.mjs         responsive <picture> markup
└── refcheck.mjs        verify every reference still resolves
```

---

## HOW THEY FIT TOGETHER

```
   ┌──────────────────────────────────────────────────────────────┐
   │ 1. GET A REFERENCE                                           │
   │    Export a DESIGN.md from a site you love        → repo 5   │
   │    or pick one of 68 ready-made systems           → repo 3   │
   ├──────────────────────────────────────────────────────────────┤
   │ 2. OR HAVE ONE MADE                                          │
   │    No reference in mind? Build a system for your  → repo 2   │
   │    kind of business. 192 product types.                      │
   ├──────────────────────────────────────────────────────────────┤
   │ 3. SET THE INTENSITY                                         │
   │    Three dials: variance, motion, density         → repo 1+4 │
   ├──────────────────────────────────────────────────────────────┤
   │ 4. BUILD AGAINST IT                                          │
   │    Every page follows that one file.                         │
   ├──────────────────────────────────────────────────────────────┤
   │ 5. ENFORCE IT                                                │
   │    Lint the rendered page. Fix every FAIL.        → repo 6   │
   └──────────────────────────────────────────────────────────────┘
```

**Recommended order of adoption**

| If you have… | Do this |
| --- | --- |
| Nothing yet | Repo 2 (system) → repo 6 (enforcement) |
| A brand already | Repo 5 (extract it) or repo 3 (borrow one) → repo 6 |
| A site that looks AI-made | Repo 1 (taste + motion) → repo 6 |
| A team, many screens | Repo 3 or 5 → write one `DESIGN.md` → repo 6 on every PR |
| A one-off landing page | Repo 2 → repo 1's dials → ship |

---

## PROVENANCE

| Source | License | What this package takes |
| --- | --- | --- |
| Nutlope/hallmark | MIT | references, scripts, gate set, floor, flow |
| Leonxlnx/taste-skill | MIT | skill, 11 references, 6 libraries, scripts, assets |
| nextlevelbuilder/ui-ux-pro-max-skill | MIT | 12 catalogs, 22 stack files, search scripts |
| VoltAgent/awesome-claude-design | MIT | the 68-system index |
| bergside/design-md-chrome | MIT | the 4 DESIGN.md generators, skill blueprint |

Licenses ship in the package root as `LICENSE-*.txt`. Star counts are a snapshot; the repos move.
