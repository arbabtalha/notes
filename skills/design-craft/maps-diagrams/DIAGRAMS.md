# DIAGRAMS

Load this file when the page has to **explain a system**. A diagram is the highest-value asset on a
software page and the most commonly faked. Geometry that is geometry is a first-class medium (gate
47c); a screenshot-shaped drawing of a diagram is the tell.

Hallmark's `19-map-diagram` macrostructure frames it. **This file is about drawing it.**

---

## 1. Pick the diagram from the question, not from taste

| The reader's question | The diagram |
| --- | --- |
| *What are the parts, and what talks to what?* | **Architecture / component** |
| *What happens, in what order?* | **Flowchart** |
| *Who calls whom, and when?* | **Sequence** |
| *What are the things, and how do they relate?* | **Entity–relationship** |
| *What states can this be in?* | **State machine** |
| *Who reports to whom?* | **Org chart** |
| *When did it happen?* | **Timeline** |
| *How do these ideas connect?* | **Concept map** |
| *What does it look like inside?* | **Annotated cutaway** |
| *How does one decision branch?* | **Decision tree** |
| *What is this thing made of, in proportion?* | **Stack / layer diagram** |

Getting this wrong produces a diagram that is beautiful and useless. **Name the question in the
caption** — it keeps you honest and it is the diagram's real title.

---

## 2. The floor for every diagram

These are non-negotiable and they are what separate a drawn diagram from a generated one.

1. **Real content only.** Real service names, real table names, real states, real people's roles. An
   invented "Service A → Service B" diagram is gate 46a in geometry.
2. **One reading direction.** Left→right or top→bottom, chosen once, held. A diagram that reverses
   direction mid-canvas reads as a scribble.
3. **One accent.** The thing the diagram is *about* — the new component, the slow step, the branch the
   doc is explaining — takes the accent. Everything else is ink, muted ink and rule.
4. **Labels in the body face**, sentence case, untracked, a step smaller (gate 67). **Labels are never
   in tracked capitals.** They are never monospace unless the content is code (gate 64).
5. **Lines carry meaning.** Solid = a call or a data flow. Dashed = async, optional or eventual. Dotted
   = external. Decide once, put it in the legend, never mix.
6. **A legend whenever there are two or more line styles or two or more node kinds.**
7. **No shadows, no bevels, no gradients, no 3-D extrusion, no glow** (gates 29, 47c). A node is a
   shape; depth is a lightness step.
8. **Text never sits on a line.** Route lines around labels, or label with a small ground-coloured
   pad — gate 73 bans text painted under another element.
9. **Space is a tool.** Wide gaps between layers, tight gaps within a layer. That is what makes a
   diagram scannable without a single rule.
10. **Every diagram is a `<figure>`** with a caption that says what it shows, in the client's language.

---

## 3. Construction, in order

Do it in this sequence. Skipping step 2 is why most generated diagrams are unreadable.

1. **Write the list first.** Every node, every edge, in text. Ten lines. If you cannot write the list,
   you do not understand the system and no amount of drawing will fix it.
2. **Group before you place.** Which nodes belong together? Those groups become the layers, the
   columns, the swim lanes. **The grouping is the diagram.** Placement is decoration on top of it.
3. **Choose the grid.** 8px base. Layers 64–96px apart, siblings 16–32px apart. One grid, held.
4. **Place nodes on the grid.** Node widths from a small set of three or four, never arbitrary.
5. **Route the edges.** Orthogonal (90°) for architecture and flow; curved for concept maps and
   network; straight for sequence and timelines. Rounded corners at 2–4px, consistent.
6. **Label last**, on the edge midpoints, above the line with a pad.
7. **Squint test.** Blur your eyes: can you still see the layers? If everything is the same weight,
   nothing is a hierarchy.
8. **Cut one thing.** There is always one node or one label that carries no information. Remove it.

---

## 4. Architecture / component diagrams

The most requested, and the easiest to make dishonest.

- **Layers as horizontal bands**, named on the left in `--color-muted`. Client → API → data, or edge →
  service → store.
- **A boundary is a rectangle**, drawn with a hairline. Never a shaded 3-D box.
- **The thing being sold or explained gets the accent.** Not the user's browser, not "Internet".
- **Show one request's path**, drawn as a single heavier line. This turns a static inventory into a
  story.
- **Protocol and payload on the edge label**, in the body face: `POST /v1/invoices`, not "sends data".
- **Third parties get a different mark** (dashed box, muted), because the reader needs to know what
  leaves the building.
- **Do not draw the queue as an icon of a stack of envelopes.** Draw it as a shape in the flow.

---

## 5. Flowcharts and process diagrams

- **Verbs in the boxes**, one verb each. "Validate payment", not "Payment Validation".
- **Decisions are diamonds**, and each exit is labelled with the condition: `yes` / `no` /
  `insufficient funds`. An unlabelled branch is the most common flaw.
- **One entry point, and it is at the top or the left.** One or two exits.
- **No more than 9 boxes** on one canvas. Past that, split into two diagrams with a connector named in
  the caption, or turn it into a table.
- **The happy path is the straight line.** Failures hang off it; they never take the main axis.

---

## 6. Sequence diagrams

- **Actors across the top, time down**, in the body face, left to right in the order they first speak.
- **The call is the arrow**, labelled with the method and the payload shape. The return arrow is
  dashed and thinner.
- **A vertical lifeline** per actor; activation bars only if the timing is the point.
- **Nothing crosses an arrow.** No label overlapping a lifeline.
- **Cap at five or six actors**, one scenario, real method names.

---

## 7. Entity–relationship diagrams

- **Real table and column names**, in the code face (this is the one place mono is right — gate 64
  allows it because the content *is* code).
- **Cardinality on the line**, `1`, `many`, or crow's foot, chosen once and shared.
- **Primary keys marked**, foreign keys marked differently. Both in the legend.
- **Group by domain**, not alphabetically.
- **Show the columns that matter and say "…" for the rest.** A 60-column ERD is a database dump.

---

## 8. State machines

- **States are rounded rectangles**, in the active voice: "Awaiting approval", not "Pending".
- **The transitions are the content** — every edge labelled with the event that fires it.
- **Terminal states marked**, entry state marked.
- **Impossible transitions shown as absent**, and said so in the caption if the reader might expect
  them. Absence is information.
- **Lay it out by lifecycle**, left to right, so time reads as direction.

---

## 9. Org charts, timelines, concept maps

**Org chart.** One box per role, not per person, unless the page is *about* the people. Reports flow
down. Solid line = direct report; dotted = functional. Under 60rem it becomes an indented list.

**Timeline.** Time on one axis, events as ticks. Real dates only. Do not mix scales (a decade and an
hour on one axis). Vertical on mobile. If the page's job is *when*, a timeline is stronger than prose.

**Concept map.** Curved edges, concepts as plain labels with no boxes. The **relationship is the
label** — "causes", "contradicts", "precedes". An unlabelled concept map is a cloud.

---

## 10. Annotated cutaways and stack diagrams

- **The outline is one weight**, the annotation leader lines are hairlines.
- **Leaders end exactly on the edge** they annotate, with a 2px dot. Never a fat arrow.
- **Annotations read outward**: label, then value, then a hairline to the point. Two per side maximum.
- **Never draw a real object from memory.** If the page needs a cutaway of a real product, use a real
  photograph or the real CAD silhouette. A drawn-from-memory machine is gate 80 (the drawn
  illustration).

---

## 11. Implementation — pick the cheapest honest route

| Route | Use it for | Notes |
| --- | --- | --- |
| **Hand-written inline SVG** | Almost everything. Diagrams are small. | Best: greppable, tokenisable, no dependency, no build step |
| **HTML + CSS grid** | Layered architecture, swim lanes, org charts | Flex/grid for placement, one SVG overlay for edges if needed |
| **Mermaid → exported SVG** | You need it *fast* and it is documentation, not design | Export once, restyle the SVG to the tokens, never ship the default Mermaid theme |
| **D3** | Data-driven or interactive topology | Only when the diagram is generated from real data |
| **A diagram library** | Never for a marketing page | Its default theme is a tell |

**The Mermaid trap.** Default Mermaid output ships pastel fills, rounded corners, a clown palette and
the wrong font. If you use it: export, then strip the fills to `var(--color-surface)`, set strokes to
`var(--color-rule)`, set the font to the body face, and put the accent on exactly one node. Otherwise
it is worse than no diagram.

### SVG skeleton

```html
<figure>
  <svg viewBox="0 0 720 360" role="img" aria-labelledby="d-title d-desc">
    <title id="d-title">Where Tracejam sits</title>
    <desc id="d-desc">Browser calls the API; Tracejam sits between the API and the database.</desc>

    <!-- layers -->
    <rect x="0" y="24" width="720" height="88" fill="var(--color-surface)"/>
    <text x="16" y="72" fill="var(--color-muted)">Edge</text>

    <!-- nodes -->
    <rect x="200" y="48" width="140" height="44" rx="4"
          fill="var(--color-surface)" stroke="var(--color-rule)"/>
    <text x="270" y="75" text-anchor="middle" fill="var(--color-ink)">Your API</text>

    <!-- the one accent -->
    <rect x="200" y="148" width="140" height="44" rx="4"
          fill="var(--color-accent)"/>
    <text x="270" y="175" text-anchor="middle" fill="var(--color-accent-ink)">Tracejam</text>
  </svg>
  <figcaption>Browser, then API, then database. Tracejam sits between the last two.</figcaption>
</figure>
```

Rules for the SVG: `viewBox` only (no fixed size), every colour a token (gate 48), `role="img"` with
`<title>` + `<desc>` or `aria-hidden` with a real text legend (gate 33), and text at 13–16px so it
never falls under gate 75.

---

## 12. Access — the diagram must survive without the SVG

1. **A `<desc>` or a table carrying every fact.** Not "a diagram of our system" — the actual nodes and
   edges, in a sentence or in a table below.
2. **Colour never alone.** Node kinds differ by shape and label as well as hue.
3. **Contrast:** label ≥ 4.5:1 on its node fill; a line that carries information ≥ 3:1 (gate 40).
4. **Text is selectable, not outlined.** Convert-to-outlines is a design crime here — it destroys
   search, translation and accessibility.
5. **Reduced motion collapses** any ink-on, draw-on or travelling-dash effect (gate 27).
6. **Under 60rem** the diagram either scrolls inside a wrapper, or re-lays out vertically. It never
   shrinks to 8px labels.

---

## 13. Before you ship a diagram

- [ ] The question is named in the caption.
- [ ] The list of nodes and edges was written before anything was placed.
- [ ] Nodes are grouped, and the grouping is visible.
- [ ] One reading direction, held.
- [ ] One accent, on the thing the diagram is about.
- [ ] Every label real, sentence case, untracked, ≥ 4.5:1.
- [ ] Two or more line styles → a legend exists.
- [ ] Every decision branch is labelled.
- [ ] No shadow, bevel, gradient, glow or 3-D.
- [ ] Squint test passes: the layers are visible when blurred.
- [ ] A text alternative carries every fact.
- [ ] Text is real text, not outlines.
- [ ] Reduced motion collapses every animation.
- [ ] `sloplint.mjs` reports 0 FAIL.
