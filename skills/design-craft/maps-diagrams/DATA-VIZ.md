# DATA VIZ

Decision layer for charts, figures, KPIs and dashboards.

> **`references/data-viz.md` is the construction manual** — bar thickness, gridlines, the one y-axis,
> the colour ramp, the honesty rules. Read it when you draw. **This file is the selection layer** — which
> form the data wants, which library to reach for, and how a chart survives accessibility. Read it
> before you draw.

Also load `references/data-viz.md` when the shape is **Stat-Led** or **Workbench**, or the prompt
mentions charts, data or a dashboard.

---

## 1. Choose the form from the data, not from the library

| The data is | The form is | Never |
| --- | --- | --- |
| One value | A stat tile: a large figure and a worded qualifier | A one-bar chart, a gauge, a donut |
| Two to five values compared | A stat row, or horizontal bars | Vertical bars with a legend |
| A series over time | A line; a sparkline when it rides inside another component | A column chart with 40 columns |
| More than ~7 categories | A table | More colours |
| Parts of a whole | A stacked horizontal bar | A pie, a donut, a gauge, a treemap of 3 slices |
| Correlation between two variables | A scatter | Two y-axes |
| Distribution | A histogram, or a strip/jitter plot | A smoothed line pretending to be data |
| A funnel | Named stages with real counts, and the drop stated | A decorated funnel graphic |
| Performance against target | A bar with a target tick | A speedometer |
| Hierarchy | An indented tree, or a nested bar | 3-D exploded pie |
| Flow between states | A Sankey, only with real volumes | A Sankey as decoration |
| Geography | A choropleth or a proportional-symbol map (`MAPS.md`) | A dotted world map with random pins |
| A single change | A number and a sentence | A chart |

**The most underused form is emphasis:** one accent series, everything else neutral. If every series is
loud, none is.

### The full catalog

`system/data/charts.csv` holds **26 data types** with, for each: best chart type, secondary options,
when to use, **when NOT to use**, data volume threshold, colour guidance, **accessibility grade**,
accessibility risk, accessibility notes, a11y fallback, **library recommendation** and interaction
level.

```bash
column -s, -t < system/data/charts.csv | grep -i "part-to-whole"
grep -i "trend over time" system/data/charts.csv
```

Consult it whenever the data shape is not obvious, or the chart carries a number the page leans on.

---

## 2. The chart's job on a page

A chart on a marketing or product page is **not an analytics screen**. It exists to make one point.

1. **One finding, stated in words, above or beside the chart.** The chart is the evidence, not the
   argument. If the sentence would be true with the chart removed, delete the chart.
2. **One hero figure** per screen (a stat tile), one supporting chart, one table. That is the whole
   dashboard bar. **The KPI wall with six gauges is the tell this discipline exists to kill.**
3. **Real numbers or a labelled slot.** A fabricated series is worse than an empty slot (gate 46a).
   Sample data lives only inside a built product sample, reads as a sample (totals sum, dates
   sequence), and is never a figure a visitor could take as a claim. Stamp `data: sample`.
4. **Bars start at zero.** A truncated axis that exaggerates a delta is the numeric version of an
   invented metric. If the data genuinely lives in a narrow band, say so: "axis starts at 94%".
5. **One y-axis.** Never two. Two series with different units get two small multiples.

---

## 3. Colour, within a one-accent page

`system/data/charts.csv` assumes a general 8-hue categorical palette. On a page built to this
skill's discipline that palette would fight everything else, so the mapping is:

| Need | Do this |
| --- | --- |
| Single series | The accent |
| Multi-series | A **lightness ramp on the accent hue** (L steps of ~12–15%, chroma constant), fixed order, never cycled |
| Context / reference series | `--color-muted` |
| A second hue | Only under a declared **Full-palette** posture, from the declared roles, never invented mid-chart |
| Highlighting one bar | Accent on that bar; the rest at `--color-muted` |
| Labels, values, axis text | `--color-ink` / `--color-muted` — **never the series colour** |
| A series identified in text | A swatch beside the label, not dyed words |
| Every numeric surface | **Tabular numerals** (F6) |

---

## 4. Construction — the non-negotiables

Full detail in `references/data-viz.md`. The short version:

- **Bars** ≤ 24px thick, 2–4px gaps, baseline at zero, rounded only at the data end, ≤ 2px.
- **Lines** 2px stroke; markers only at annotated points (≥ 6px).
- **Gridlines** 1px solid `--color-rule`, **never dashed**, three to five horizontal lines.
- **No mark shadows, no 3-D, no gradients in marks.** The one exception is a sparkline's fade-to-
  transparent fill.
- **Sparklines** inside components: no axes, no grid, no second colour.
- **Inline SVG written for the data, no chart library**, on a marketing page. A chart library's default
  theme is a tell: its own font, its own gridlines, its own palette.
- **Every colour a token** (gate 48). Every chart a `<figure>` with a `<figcaption>`.

### When a library is right

| Situation | Library |
| --- | --- |
| A marketing or product page chart | **None.** Hand-written SVG |
| A real analytics screen, many chart types | Recharts (React), Chart.js, or ECharts |
| Large data, custom interaction | D3 |
| Geographic | MapLibre GL, Leaflet, D3-geo (`MAPS.md`) |
| Terminal / docs | Sparkline glyphs, or plain text tables |

With a library: override **all** of font, colour, gridline, tooltip, axis and legend styling to the
tokens. A half-themed chart is worse than no chart. Check `system/data/stacks/<stack>.csv` for the charting
idiom your framework expects.

---

## 5. Accessibility — the graded part

`charts.csv` grades every data type on accessibility. The universal rules:

1. **Colour is never the only channel.** A series differs by mark shape, line style, direct label or
   position as well as hue.
2. **Direct labels beat a legend.** Put the series name at the end of its line where the space exists.
3. **A data table is the fallback**, not a compromise. Wrap it in `<details>` if it would dominate the
   screen, and never hide it inside a hover tooltip only.
4. **`role="img"` with `<title>` + `<desc>`** carrying the finding, or `aria-hidden` plus the table.
5. **Contrast:** text ≥ 4.5:1; marks and rules ≥ 3:1 against their ground (gate 40).
6. **Tooltips:** reachable by keyboard, hover delay 800–1000ms and focus delay 0 (gate 17), dismissible
   on Escape, never the only source of a fact.
7. **Reduced motion:** counting-up figures, draw-on lines and animated bars collapse to their final
   state under `prefers-reduced-motion: reduce` (gate 27).
8. **No auto-rotating carousels of charts** (gate 18).

See `system/data/ux-guidelines.csv` for the severity-tagged UX rules, and
`references/interaction-and-states.md` for tooltip and focus behaviour.

---

## 6. Figures and stat tiles

- **A figure needs its unit and its source.** `4,200 kWh`, not `4200`.
- **Tabular numerals** on every figure column so digits do not jitter.
- **A bare figure as the hero headline is a Reflex gate (46b)** — it needs the line that says what it
  means.
- **Never a counting-mark device** — 24 identical ticks standing for 24 bottles is gate 82. Set the
  number in type.
- **Never the echo** (gate 69): one fact printed in four sections reads as filler.
- **A large figure is a signature only if the page is built around it**; otherwise it is decoration.

---

## 7. Dashboards

A dashboard is an **app screen**, so it follows `taste/references/app-screens.md` for its own rules
(quiet borders, small labels and repeated panels are normal there). Then:

- **Three levels only:** the one number that matters, the chart that explains it, the table that proves
  it. Anything else is a second page.
- **No KPI wall.** Six gauges side by side is the fastest way to say nothing.
- **Density is fine here** — this is a screen people work in, not a page they scroll. But every border
  is one hairline weight, every label one step smaller, and every panel one radius.
- **Empty, loading, error and zero states are designed**, not left to the framework
  (`references/interaction-and-states.md`).
- **Real columns, real units, real date formats.** A dashboard with `Lorem` headers is a wireframe.
- Check `system/data/app-interface.csv` (33 patterns) for the screen type before inventing one.

---

## 8. Checklist

- [ ] The finding is stated in words, and the chart is its evidence.
- [ ] The form matches the data shape (checked against `charts.csv` if unsure).
- [ ] One hero figure, one chart, one table — no KPI wall.
- [ ] Real data, or a labelled slot, or `data: sample` in the stamp.
- [ ] Bars from zero; any truncated axis annotated.
- [ ] One y-axis. No dual axes.
- [ ] One accent; a lightness ramp for multi-series; text never in the series colour.
- [ ] Tabular numerals on every figure.
- [ ] No shadow, gradient, 3-D, dashed gridline or count-up device.
- [ ] A data table backs every chart; tooltips are keyboard-reachable.
- [ ] Contrast: text 4.5:1, marks 3:1.
- [ ] Reduced motion collapses every animation.
- [ ] Library fully themed, or no library.
- [ ] `sloplint.mjs` reports 0 FAIL.
