# Notebook

A page from a school notebook: lined paper with a red margin, everything outlined in pen, important words swept with a yellow highlighter, notes taped on. Warm and playful, but every control is a real, readable HTML element underneath the sketchiness. Live reference: syncem `web/ui/index.css` and `web/login.html` (github.com/Thanhbinh1905/syncem).

Tokens: [tokens.css](tokens.css). Use them by name; the ratios in its comments are the contrast budget.

## Signature moves

Use all five; together they make the style. Leave any one out and it reads as a generic "sketch" theme.

1. **Lined paper.** Page background, fixed while scrolling:
   ```css
   background-color: var(--paper);
   background-image:
     linear-gradient(90deg, transparent var(--ml), var(--margin-line) var(--ml) calc(var(--ml) + 2px), transparent 0),
     repeating-linear-gradient(180deg, transparent 0 31px, var(--rule) 31px 32px);
   background-attachment: fixed;
   ```
   `--ml` is 40px on phones; on wide screens put the margin just left of the content column.
2. **Pen outlines.** 2px `--ink` borders with the irregular radii `--r1`..`--r4` (from PaperCSS). Neighbours alternate radii and tilt by ±0.3 to ±3 degrees; big surfaces tilt least. Shadows are offset and unblurred (`--shadow`).
3. **Marker highlight.** Hover and focus sweep a highlighter behind the text, not a background box:
   ```css
   .hl { background: linear-gradient(100deg, transparent 2%, var(--marker) 4% 94%, transparent 97%) no-repeat 0 62% / 0% 68%;
         transition: background-size var(--t-marker) ease; box-decoration-break: clone; }
   .row:hover .hl, .row :focus-visible .hl { background-size: 100% 68%; }
   ```
4. **Tape and notes.** Dialogs, sheets and photos get a strip of tape (`--blue-soft` at 75-80% opacity, 80-90px wide, rotated -3deg, half over the top edge). Toasts and empty states are sticky notes (`--note`, soft blurred shadow, rotated -1.5 to -2deg).
5. **One coral accent.** The single strongest action per screen is coral; scribble underlines, count rings and the drop zone use `--coral`. Everything else stays ink, blue and yellow.

## Components

| Component | Recipe |
| --- | --- |
| Card / list | `--card`, `--stroke` ink border, `--r1`, `--shadow`; rows split by 2px dashed `--dash` |
| Primary button | `--coral-ink` fill, white text, 2.5px border, `--r2`, `--shadow-press` that collapses on `:active` (translate 3px); a slow ±0.8deg wobble, off under reduced motion |
| Secondary button | `--card` fill, ink text, yellow on hover |
| Tabs / breadcrumbs | bookmark tabs: `--tint-blue`, top corners rounded, no bottom border, current tab `--tint-yellow` and slightly larger, alternating ±1deg, a pen line underneath |
| Chip / select | 36px tall, `--r2`, custom hand-drawn chevron |
| Input | no box: a 2.5px pen underline with an uneven radius; focus sweeps the marker behind it |
| Checkbox | hand-drawn square SVG, a coral tick that draws in when checked; the real input is visually hidden, not removed |
| Count / badge | number inside a coral ring with an irregular radius |
| Progress | pen-outlined track, diagonal hatching fill (blue, green when done, red when failed) |
| Sheet / dialog | taped `--card`; bottom sheet on phones, centred above 640px |
| Media viewer | dark backdrop, the photo inside a polaroid (white frame, wide bottom with the caption, tape, -1.2deg) |
| Empty state | sticky note with title and hint, a coral hand-drawn arrow pointing at the action |
| Icons | stroke-only, 2px, round caps, slightly uneven paths; `currentColor` |

## Type

- **Patrick Hand** (OFL, has the Vietnamese subset) for headings, labels, buttons, notes and short UI text. It runs small: 19px body, 20-21px names, 24px+ for titles. Numbers keep `font-variant-numeric: tabular-nums`.
- For long reading or dense data, pair it with a readable body face that also has Vietnamese: **Nunito** or **Be Vietnam Pro**. Keep Patrick Hand for the headings there.
- Other casual faces with Vietnamese, for variants: Itim, Mali, Pangolin, Shantell Sans, Patrick Hand SC. **Without** Vietnamese, so never use them: Caveat, Kalam, Gochi Hand, Comic Neue, Architects Daughter, Gaegu, Neucha, Short Stack.
- Self-host with `unicode-range` subsets. A Vietnamese page needs the `latin` file *and* the `vietnamese` file (base letters live in latin), so preload latin and let the others load on demand; `font-display: swap`.

## Motion

Small and physical: draw-in of scribbles (`stroke-dasharray`, ~1.2s, once), rows popping in with 40ms stagger, the marker sweep, the button press, the primary button's slow wobble. All of it stops under `prefers-reduced-motion: reduce`.

## Building the sketchiness

- Interactive parts: irregular `border-radius` on real HTML. It keeps text crisp, selectable and accessible.
- Decorative art only (`aria-hidden`): hand-drawn SVG paths, rough.js (MIT, under 9 kB, use a fixed `seed` so shapes do not change between renders), or SVG `feTurbulence` + `feDisplacementMap` for wobble. Never filter text.

## Avoid

- White text on `--coral` below 24px: it is 3.1:1. Use `--coral-ink` for filled buttons.
- `--blue`, `--coral` or a plain green for small text; use the `-ink` variants.
- Tilting text blocks that people read line by line; tilt the container a little, never long paragraphs.
- More than one coral element competing on a screen.
- Clipping Vietnamese capitals: test "ỆỘẪ Ặ" at the tightest line-height you use.
