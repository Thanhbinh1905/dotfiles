# Style library

Approved visual directions. Each style lives in its own folder with two files:

- `STYLE.md`: the idea in one paragraph, the signature moves, components, motion, type, what to avoid, and a live reference.
- `tokens.css`: every color, radius, shadow, font and timing as CSS custom properties, with contrast ratios in comments.

| Style | Feel | Reference |
| --- | --- | --- |
| [notebook](notebook/STYLE.md) | Lined paper, pen outlines, marker highlights, one coral accent; playful and warm | [STYLE.md](notebook/STYLE.md) |

## Adding a style

Add a style only after the user picks it from variants and says to keep it.

1. Copy the shape of `notebook/`: a `STYLE.md` with the same headings and a `tokens.css`.
2. Measure every text/background pair in `tokens.css` and write the ratio beside it. Text pairs reach 4.5:1 (3:1 at 24px and up); a color that cannot is marked decorative.
3. Add a row to the table above with the style's name, feel, and reference.
