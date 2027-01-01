# MAPS

Load this file when the subject has **a place, a route, a network or a floor**. A map is a
first-class medium in this skill, not a fallback for a missing photograph — geometry that is geometry
is the strongest thing a page can show when there is no picture (gate 47c).

Hallmark's macrostructure `19-map-diagram` frames the map on the page. **This file is about drawing
the map itself.**

---

## 1. Decide which kind of map

Five kinds, five different jobs. Getting the kind wrong is the only fatal error here.

| Kind | The question it answers | What must be real |
| --- | --- | --- |
| **Geographic** | *Where is it?* | Real coordinates, real coastline, real road names |
| **Route / transit** | *How do I get there, and when?* | Real stops, real times, real line names |
| **Wayfinding / floor plan** | *Where do I go once I'm inside?* | Real rooms, real numbering, real entrances |
| **Network / topology** | *What connects to what?* | Real nodes, real edges, real direction of flow |
| **Abstract landscape** | *Where does this sit among the others?* | Real categories and real distances between them |

If the page's question is *when*, it is a **timetable**, not a map (see `DIAGRAMS.md` § Timelines).
If the page's question is *how much*, it is a chart (see `DATA-VIZ.md`).

---

## 2. The honesty rules — these come first

A map is the most believable kind of drawing. It is therefore the easiest to fake, and the most
damaging when faked. **Gate 46a binds here hardest.**

1. **Never invent a coordinate, a distance, a stop, a time or a room number.** A made-up map is an
   invented metric drawn in ink.
2. **Never redraw a coastline from memory.** Pull a real GeoJSON/TopoJSON or draw an abstract
   schematic that never claims to be geography. The schematic is honest; a wobbly invented coastline is
   not.
3. **Never distort a scale silently.** If the map is not to scale, say so in the caption. If a section
   of the map is expanded, mark the break.
4. **Never decorate with a map.** A dotted world map behind a headline, with no meaningful pins, is the
   `47c` tell — a graphic pretending to be information.
5. **Credit the source** of any boundary, basemap or dataset in the footer, like a library photograph
   (`references/imagery.md` §2).
6. **No real brand and no real person's address** unless the user supplied it (`references/brand-truth.md`).

If you have no real data: draw the **schematic** of the thing (the route as a line of stops in order,
the floor as a rectangle of rooms) and label it as a schematic. Do not draw a fake globe.

---

## 3. Geographic maps

### The projection is a decision, not a default

| Projection | Use it when | What it does |
| --- | --- | --- |
| **Web Mercator** | Street-level, city, zoom and pan | Correct shape locally, **lies about area** — never for a world map showing quantities |
| **Equal-area** (Albers, Mollweide, Equal Earth) | Any world or country map carrying a number | Preserves area; right for density and share |
| **Equirectangular** | A graticule-led, technical, data-plate look | Simple, honest, no drama |
| **Orthographic** | One hemisphere, a "seen from space" feel | Globe-like, hides the rest of the planet |
| **Schematic / not to scale** | Transit, network, emphasis | Never claims to be geography — say so |

**Never** let the projection be the thing a viewer could be misled by. State it in the caption when it
matters ("equal-area", "not to scale").

### Construction

- **Basemap:** one weight of line, one tint of ground. Coastline at ~1.25px, internal borders at
  0.75px, both at `--color-rule` or one step stronger. No drop shadows, no bevels, no 3-D extrusion
  (gate 47c).
- **Ground:** one flat tint, a step off the page's paper. Water is the same treatment as land but a
  different tint — never a blue gradient.
- **Labels:** the body face, sentence case, untracked (gate 67). Place names in `--color-muted`, the
  subject in `--color-ink`.
- **Pins and markers:** one shape, one accent. **Never** an emoji map pin (gate 30a). A pin is a
  6–10px circle, a small square, or a labelled point — not a teardrop with a shadow.
- **The one accent** goes on the thing the page is about: this city, this route, this site. Every
  other mark is neutral.
- **Route lines:** 2–3px, with a slight offset outline if they cross a busy basemap; square or round
  caps, chosen once. Direction shown with one arrowhead at the end, not a chain of chevrons.
- **Zoom and pan:** only if it genuinely helps. A static, well-cropped map beats a broken interactive
  one. If interactive, it needs keyboard access and a text alternative (see §7).

### Technical route — plain SVG, no library

Preferred, because it is inspectable, greppable and does not ship 300 KB:

```html
<figure>
  <svg viewBox="0 0 800 520" role="img" aria-labelledby="map-title map-desc">
    <title id="map-title">The Tyne at Newcastle, with the three sites marked</title>
    <desc id="map-desc">River running west to east; sites at Ouseburn, Quayside and Dunston.</desc>
    <!-- ground -->
    <path d="..." fill="var(--color-surface)"/>
    <!-- water -->
    <path d="..." fill="var(--color-ground)" stroke="var(--color-rule)" stroke-width="1.25"/>
    <!-- the one accent -->
    <circle cx="412" cy="233" r="7" fill="var(--color-accent)"/>
  </svg>
  <figcaption>Ouseburn, Quayside and Dunston. Not to scale.</figcaption>
</figure>
```

- `viewBox` only, no fixed width/height — it must scale.
- Every colour a token (gate 48).
- `role="img"` plus `<title>` and `<desc>`, or `aria-hidden="true"` with a real text legend carrying
  every fact (gate 33).
- The caption carries the scale, the source and the date.

**With real geometry:** MapLibre GL, Leaflet or D3-geo are all fine when the page genuinely needs
geography. Keep the style file minimal — grayscale ground, one accent, hairline roads. **Never ship a
basemap that fights the page's palette.** Restyle it, or use a light gray-vector basemap and apply a
CSS filter to pull it toward the theme's ink.

---

## 4. Route and transit maps

The strongest map a small business has: the route it actually runs, the ferry it actually catches, the
line it actually serves.

- **Stops in order**, with real names and, if the page's job is a trip, real times.
- **A line, not a path.** Transit maps are diagrams: 45° and 90° angles only, stops as ticks or
  circles, interchanges as a doubled circle or a pill.
- **One line, one colour** — and with this skill's one-accent discipline, that colour is the accent.
  A second line takes a lightness step of the same hue, not a different hue (`DATA-VIZ.md` § Colour).
- **Time is data.** A timetable beats a map when the question is *when*. Combine them: the map shows
  the shape, the table below shows the times.
- **The "you are here" is optional and usually a mistake.** If the page is for a visitor, the useful
  marks are the stops and how long each leg takes.

---

## 5. Wayfinding and floor plans

- **One entrance marked.** The first thing anyone looks for.
- **Rooms labelled with their real function**, not "Space A". Use the client's own words.
- **Circulation in a lighter tint** than the rooms, or the plan reads as a maze.
- **Doors as gaps**, not symbols. Windows as a thinner line.
- **A north arrow and a scale bar**, drawn in one weight, only if they are true.
- **Under 60rem**: a floor plan does not shrink to a thumbnail. It becomes an ordered list of
  destinations with their level and nearest entrance, or it scrolls sideways inside a wrapper
  (`references/responsive.md`).

---

## 6. Network and topology maps

- **Direction of flow is the point.** Arrowheads on edges, consistent size, never a chain.
- **Node size** encodes one thing only. **Node colour** encodes one thing only. Never both meaning the
  same variable twice.
- **Edges do not cross if a layout will avoid it.** Run the layout (force-directed, layered, or
  manually) — do not hand-place nodes until it "looks busy".
- **Labels beat a legend.** If a node can carry its own name, it should.
- **Draw the empty state.** What does the map look like with no connection? That is often the more
  honest picture.
- **The system map of software** follows `DIAGRAMS.md` § Architecture.

---

## 7. Access, fallback, mobile

Non-negotiable, and mostly Floor gates:

1. **A text alternative carrying the facts.** Not "a map" — the actual content: every stop, every
   room, every node and edge that matters. A `<desc>`, a `<figcaption>`, or a table below.
2. **Colour never carries meaning alone.** A route is differentiated by its line weight, its label or
   its dash pattern as well as its hue (gate 40 for contrast, and the W3C non-colour rule).
3. **Contrast:** every label ≥ 4.5:1 against its ground; a hairline that carries information ≥ 3:1
   (gate 40).
4. **Keyboard:** if it zooms or pans, it focuses, arrows move, `+`/`-` zoom, Escape resets, and
   `:focus-visible` appears instantly (gate 26a). A mouse-only map is not shipped.
5. **Touch:** 44px hit targets on any pin (`39b` allows 32–40px in app UI with expanded hit area).
6. **Reduced motion:** any dashed-line animation, pulsing pin or draw-on effect collapses under
   `prefers-reduced-motion: reduce` (gate 27).
7. **Mobile under 60rem:** the map either scrolls sideways inside a wrapper with a visible cue, or
   collapses to an ordered list. Never a 320px-wide map with 8px labels (gate 75).

---

## 8. The map's reveal, if any

One reveal, capped: **node-by-node or stop-by-stop ink-on as the map enters the viewport, up to five
elements, once** (Hallmark macrostructure 19). Beyond five, the map is noise rather than arrival.

Nothing else on a map animates. No pulsing pins, no rotating globes, no travelling dashes on a route
unless the journey is the page's one subject — and even then, under reduced motion it is a static line.

---

## 9. Before you ship a map

- [ ] The kind of map is named and it matches the question.
- [ ] Every coordinate, stop, room and time is real, or the thing is labelled a schematic.
- [ ] The projection is stated when it could mislead.
- [ ] The scale (or its absence) is in the caption.
- [ ] The source is credited in the footer.
- [ ] One accent, one mark shape, no emoji pin, no drop shadow, no 3-D.
- [ ] Labels: body face, sentence case, untracked, ≥ 4.5:1.
- [ ] A text alternative carries every fact.
- [ ] Keyboard works, or it does not zoom.
- [ ] Under 60rem it collapses or scrolls; nothing is under 12px.
- [ ] Reduced motion collapses every animation.
- [ ] `sloplint.mjs` reports 0 FAIL.
