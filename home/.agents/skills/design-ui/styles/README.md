# Style library

Looks the user has approved. Each style lives in its own folder with two files:

- `STYLE.md`: the idea in one paragraph, the signature moves, components, motion, type, what to avoid, and a live reference.
- `tokens.css`: every color, radius, shadow, font and timing as CSS custom properties, with contrast ratios in comments.

| Style | Feel | Approved for | Reference |
| --- | --- | --- | --- |
| [notebook](notebook/STYLE.md) | Lined paper, pen outlines, marker highlights, one coral accent; playful and warm | syncem (2026-12-05) | github.com/Thanhbinh1905/syncem `web/ui/` |

## Adding a style

Add one only after the user picks it from variants and says to keep it.

1. Copy the shape of `notebook/`: a `STYLE.md` with the same headings and a `tokens.css`.
2. Measure every text/background pair in `tokens.css` and write the ratio beside it. Text pairs reach 4.5:1 (3:1 at 24px and up); a color that cannot is marked decorative.
3. Add a row to the table above, with the project it was approved for and the date.
