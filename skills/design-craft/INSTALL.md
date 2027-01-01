# Install

Five ways, depending on what you run. Pick one. The folder works as-is — it is already a valid skill.

**The skill folder is `design-craft/`.** Everything below assumes you are in the parent directory.

---

## 1 · Claude Code

### As a personal skill (recommended)

```bash
cp -r design-craft ~/.claude/skills/design-craft
```

Restart Claude Code. The skill is discovered from its `SKILL.md` frontmatter and turns on by itself
when you ask for design work.

### As a project skill

Commit it with the repo, so everyone gets the same rules:

```bash
mkdir -p .claude/skills
cp -r design-craft .claude/skills/design-craft
git add .claude/skills/design-craft
```

### As a plugin

The folder carries no `plugin.json`, so add one if you want `/plugin` support:

```bash
cat > design-craft/.claude-plugin/plugin.json <<'JSON'
{
  "name": "design-craft",
  "version": "1.0.0",
  "description": "Design craft for websites, apps, maps and diagrams. Anti-slop floor, dealt directions, a design system for the product type.",
  "skills": ["."]
}
JSON
```

### Verify it loaded

```
> What design skills do you have?
```

Then the smoke test:

```
Build a one-page site for a knife sharpener in Peshawar. Show me the Picks block before you write any code.
```

**Pass:** you get a Picks block naming a shape, a theme, a hero posture and a signature, and it asks
for material before building. **Fail:** it starts writing HTML immediately.

---

## 2 · Cursor

Cursor reads `.cursor/rules/` and also supports skills in newer builds.

```bash
mkdir -p .cursor/rules
cp design-craft/SKILL.md .cursor/rules/design-craft.mdc
```

Add the frontmatter Cursor expects at the top of the copied file:

```yaml
---
description: Design craft for websites, apps, maps and diagrams
globs: ["**/*.{html,css,tsx,jsx,vue,svelte,astro}"]
alwaysApply: false
---
```

Then point the body at the references with **absolute or repo-relative paths**, because Cursor resolves
skill references differently:

```
The full reference library is at design-craft/references/. Read gates.md before you hand back
any page. Read craft.md for type, colour and spacing. Run:
  node design-craft/scripts/sloplint.mjs <file> --render
```

**Simplest reliable option:** keep the whole `design-craft/` folder inside the repo and reference it
from the rule. That keeps every internal link in `SKILL.md` valid.

---

## 3 · Codex CLI / OpenAI

Codex reads `AGENTS.md` at the repo root.

```bash
cp design-craft/SKILL.md AGENTS.md
```

Then add a line at the top of `AGENTS.md`:

```
The full design reference library is at ./design-craft/. Read design-craft/references/flow.md
§ Harnesses before starting, then follow this file as written.
```

Codex also reads the `AGENTS.md` in subdirectories, so you can scope it: put the page rules at the root
and the app-screen rules (`taste/references/app-screens.md`) in `src/app/AGENTS.md`.

---

## 4 · Gemini CLI

```bash
cp design-craft/SKILL.md GEMINI.md
```

Same note as Codex — point it at `design-craft/references/` for the library. You can also register the
folder as a context directory:

```bash
gemini --include-directories design-craft
```

---

## 5 · Any other agent (Windsurf, Copilot, Cline, Continue, OpenCode, Antigravity…)

Everything here is plain markdown and plain Node. There is nothing to build.

**The minimum that works:** paste `SKILL.md` into whatever the tool calls its system prompt or rules
file, and keep the `design-craft/` folder somewhere it can read. If the tool cannot read files, paste
`SKILL.md` **and** `references/gates.md` — those two carry most of the value.

**If the tool has a skills convention:**
- **Windsurf** → `.windsurf/rules/design-craft.md`
- **Copilot** → `.github/copilot-instructions.md`
- **Cline / Roo** → `.clinerules/design-craft.md`
- **Continue** → `.continue/rules/design-craft.md`
- **OpenCode** → the skill reads `references/flow.md` § Harnesses; install to `.opencode/skills/`

---

## Optional: the edit-time lint hook

Hallmark ships a hook that lints CSS as you write it, rather than only at the end. Optional, and it is
the single biggest quality jump if you are building a lot of pages.

```bash
node design-craft/scripts/install-hook.mjs
```

It installs `lint-hook.mjs` into your Claude Code settings. Remove it by deleting the hook entry, or
run `node design-craft/scripts/install.mjs --uninstall`.

---

## Optional: Python search over the catalog

`system/scripts/search.py` needs Python 3 and installs nothing:

```bash
python3 design-craft/system/scripts/search.py "medical spa"
python3 design-craft/system/scripts/search.py --domain color "warm bakery"
python3 design-craft/system/scripts/search.py --domain typography "legal"
python3 design-craft/system/scripts/search.py --stack nextjs "form validation"
python3 design-craft/system/scripts/search.py --list domains
```

No Python? The catalogs are plain CSV. `grep -i "spa" design-craft/system/data/products.csv` works
fine.

---

## Optional: generated images

If you want the skill to generate stills and comps programmatically:

```bash
export TOGETHER_API_KEY="your-key"
node design-craft/scripts/imagegen.mjs "a stack of rye loaves on a flour-dusted steel counter, early window light from the left, 50mm, shallow depth" --size 1536x1024 --out images/loaves.png
```

The skill checks for this key at pre-flight. Without it, the comp step is skipped cleanly and no
generated still is ever auto-fired.

**If you would rather prompt an image model by hand — ChatGPT, Gemini, Midjourney — you do not need
any of this.** Use `image-prompts/IMAGE-PROMPTS.txt`.

---

## Verifying the install

Pick the right check. There are two different scripts and they answer different questions.

### The functional check — does the toolchain work?

```bash
node --version                                   # 20 or newer
node design-craft/scripts/sloplint.mjs design-craft/scripts/fixtures/slopped.html
```

The fixture is deliberately bad. **Pass:** you get a list of `FAIL` lines naming real gates
(`2a purple-to-blue gradient text`, `10a transition: all`, `19 buzzword "Unleash"`, and so on).
**Fail:** nothing prints — your Node is older than 20.

Then the theme engine:

```bash
mkdir -p /tmp/scaffold-test && cd /tmp/scaffold-test
node <path-to>/design-craft/scripts/theme.mjs deal --genre modern-minimal --prompt "a bakery"
node <path-to>/design-craft/scripts/theme.mjs scaffold coral
ls    # expect tokens.css and base.css
```

**Pass:** `deal` names three themes with their materials and hero postures; `scaffold` writes
`tokens.css` and `base.css` and prints the stamp skeleton. **Fail:** `theme not found` means the theme
folder did not come along — check `references/themes/` has 50 `.md` files and 50 `.jpg` pictures.

Finally the catalog:

```bash
python3 design-craft/system/scripts/search.py --design-system "a bakery" --variance 6 --motion 3 --density 3
```

**Pass:** a full system sheet with a page pattern, a style, a complete colour set as CSS variables and
a typography pairing.

### About `refcheck.mjs`

`node design-craft/scripts/refcheck.mjs` is **Hallmark's internal validator for its own repository** —
it checks two things: that every cross-reference in the skill resolves, and that the skill's own prose
follows Hallmark's house voice rules.

Two of those voice rules will fire on this merged package, and both are expected:

- **`[dash] em or en dash` × 1,100+** — Hallmark bans em and en dashes in *generated page copy* (gate
  19, a real anti-slop rule). The vendored reference files and the documentation written for this
  package use them for ordinary readability. This does not affect any page you build.
- **`[mention] names … which does not exist`** — the vendored `TASTE-SKILL.md` and
  `design-md/SKILL-BLUEPRINT.md` mention files by convention (`skill.md`, `reference.md`) that belong to
  their own upstream layouts, not to this one.

**What actually matters is the `[link]` line.** A dead `[link]` is a real broken reference; there is one
known case, already patched. If you see more, a vendored README is pointing at a file that stayed
upstream.

So: **use `sloplint.mjs` to judge output, `refcheck.mjs` only to find dead links.** A wall of em-dash
errors from `refcheck` does not mean the install is broken.

---

## Uninstall

```bash
rm -rf ~/.claude/skills/design-craft
rm -rf .claude/skills/design-craft
```

Nothing is written outside the skill folder except the optional hook entry in your Claude Code
settings, and the working files `.design-craft/` that a run creates inside the *project* being built.

---

## Troubleshooting

| Symptom | Fix |
| --- | --- |
| Skill never triggers | Check the `description` in `SKILL.md` frontmatter is intact — the agent matches on it. Name the skill explicitly: *"use design-craft"*. |
| `sloplint.mjs` reports nothing | Node < 22. Run `node --version`. |
| `sloplint --render` fails to launch a browser | Install Chrome, Edge or Chromium. Or run without `--render` and walk `references/gates.md` by hand. |
| `theme.mjs deal` finds no theme | Pass `--genre`. Genres are editorial, modern-minimal, atmospheric, playful. |
| Internal links to `references/…` break | The tool resolved paths relative to a different root. Keep the whole folder together, or rewrite the paths in `SKILL.md` to be absolute. |
| The agent loads every reference and runs out of context | It is ignoring the routing table in §0. Say: *"Only load what §0 routes you to."* |
| `search.py` fails | It needs Python 3. Or just `grep` the CSV. |
| Generated images look like AI slop | Read `image-prompts/IMAGE-PROMPTS.txt` § The Universal Bans. Name the exclusions explicitly. |
