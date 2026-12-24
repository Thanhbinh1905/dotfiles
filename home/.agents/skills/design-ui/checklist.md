# Checklist

Every screen clears every item at the project's viewports (SKILL.md, Viewports) before it is done. Each item passes or fails on a screenshot or a step you can repeat. States apply to app screens only. Numbers come from WCAG 2.2 (the current version, 12 Dec 2024; WCAG 3 is a draft and cites nothing), Apple HIG, Android accessibility and MDN; sources are at the bottom.

## Fit

- Every element traces to a requirement or user task. No dead buttons, invented features, numbers or claims.
- Content is real for the product: its language, names, places and formats. No lorem ipsum, "John Doe" or foreign signage.
- The primary task fills the first screen. What the user must act on stays visible, never only in a toast.
- Words match where the viewer is: "this device" on a phone means the phone.
- Show the fewest concepts. Internal machinery (queues, workers, retries, harnesses) never reaches the screen; a term users already use stays technical.

## Look

- Nothing overlaps, clips or spills: long names, long Vietnamese words, two-line titles, empty and full states, error states.
- No horizontal scroll at 320px wide (1.4.10 Reflow).
- Data screens: at the primary viewport the first screen of a list shows at least as many rows as the baseline, rows sized for scanning (log-like), header sticky.
- Alignment is deliberate. In a hand-drawn style the tilt is a pattern (alternating, small), never an accident.
- The newest CSS and JS are what the browser shows: bust caches with hashed asset URLs or a version query.

- Color follows taste.md (two color families, or the monitoring status set). Status color marks only a real state, always with a word or a shape.
- One spacing scale.
- Controls in one row share one height and baseline, and native selects or date inputs are styled like the rest. Actions sit with the object they act on.
- No dead area: the main region fills its frame; empty space below the content means the layout is wrong, not done.
- An empty list is one quiet line plus its next action. A panel with nothing to show is not drawn.
- **Slop** (one is a defect, unless the project's own design system uses that move on purpose): a card trio, a strip of big figures, glow or badges on everything, gradient text, purple or neon presets, emoji as icons, one shadowed card style for every block, a hero or "Welcome back!" inside an app, an icon beside every heading, an eyebrow above a heading.

## Read

- Text contrast at least **4.5:1**; **3:1** for large text, meaning 24px and up, or 18.66px and up when bold (1.4.3). Measure, do not eyeball.
- Borders, icons, focus rings and input outlines that someone needs to see: at least **3:1** against what touches them (1.4.11).
- Body lines stay under about 80 characters (1.4.8, AAA).
- The layout survives line-height 1.5x, paragraph spacing 2x, letter spacing 0.12em and word spacing 0.16em without losing content (1.4.12).
- **Vietnamese:** the font carries the `vietnamese` subset; stacked marks on capitals (Ể, Ỗ, Ặ) are not clipped by a tight line-height or `overflow: hidden`; `text-transform: uppercase` is checked on real copy or not used.

## Touch (when phones are a target)

- Targets at least **24x24 CSS px**, or spaced so a 24px circle around each touches no other (2.5.8). Aim for **44x44** on phone controls (Apple HIG default) and keep 8px between neighbours (Android: 48dp apart by 8dp).
- `viewport-fit=cover` plus `env(safe-area-inset-*)` padding on anything fixed to the top or bottom edge.
- Full-height layouts use `svh`/`dvh` (Baseline since 2025) so iOS toolbars do not hide the bottom; `dvh` resizes while scrolling, so prefer `svh` for things that must not jump.
- iOS saves media only from HTTPS pages with the share sheet: test on the HTTPS address.

## Operate

- Every control is reachable by keyboard and its focus is visible (2.4.7) and not hidden behind sticky bars or sheets (2.4.11).
- Icon-only buttons have an accessible name; form fields have labels; each field has a `name` or `id`.
- Motion: `prefers-reduced-motion: reduce` turns off decorative and looping animation (2.3.3); nothing essential lives only in motion.
- The console shows no errors or warnings from the page.

## Text (show, don't tell)

- No sentence teaches an everyday screen: "Click here to", "Select an item to view details", "This page shows". Pre-select the likely item instead.
- Delete test: hide each sentence that is not a label, value, heading, status or error. If the user can still act, delete it.
- How parts connect, a comparison or a status overview is a diagram or table with one sentence beside it, not paragraphs.
- Text over three lines (advanced setup, reasons, logs) is folded under a summary naming what is inside.
- Icon only: close, back, next, previous, copy, search, filter, settings, more, expand, refresh, each with an accessible name and a label on hover and focus.
- Words: an action with an effect beyond the screen (send, save, merge, delete, pay, share, approve), the screen's primary action, and any action unique to this product. Name the effect and its target: "Delete 3 files", "Delete local copy", not "OK" or a bare "Delete".

## States (app screens: trigger each in the running build and screenshot it)

List the states each touched screen meets. Trigger them: stop the backend, throttle the network, empty the data, deny a permission, load 1,000 rows, disconnect mid-edit. Never fake a state or a success; if the product lacks a recovery path, report the gap.

- Loading: a skeleton in the final layout, no shift, never a false zero. Nothing under 300 ms.
- Long job: stage or percent, elapsed time, cancel; the user can leave and come back.
- Empty: first use shows the first action; an empty filter shows the filter and a clear button.
- Input: invalid input names the field and keeps the edit; submit shows pending and blocks a duplicate; success shows only after the server confirms. Submit valid input twice, reopen the item, and verify exactly one saved result.
- Failure: at the part that failed, with retry, while the rest works. Retryable failure and denied access look different.
- Out of reach: name what is unreachable and the data's age ("as of 14:32"), freeze last-known values, say what is off until it returns, and say kept input is kept. After reconnect, check with the server before retrying an uncertain write; verify no lost edit and no duplicate.
- Unavailable action: dimmed, still focusable, its reason on hover and focus. Hide it only when it can never apply in this setup.
- Interruption: a notice mid-task moves no layout, steals no focus, and stays findable after it goes.
- Long values and large data: truncation with the full value on hover and focus, a sticky header, pagination or virtualization.

## Sources

- WCAG 2.2: https://www.w3.org/TR/2024/REC-WCAG22-20241212/
- Apple HIG, accessibility (44x44 pt default, 28 minimum): https://developer.apple.com/design/human-interface-guidelines/accessibility
- Android touch targets (48x48dp, 8dp apart): https://support.google.com/accessibility/android/answer/7101858
- Safe areas: https://developer.mozilla.org/en-US/docs/Web/CSS/env and https://webkit.org/blog/7929/designing-websites-for-iphone-x/
- Viewport units: https://developer.mozilla.org/en-US/docs/Web/CSS/length
- Reduced motion: https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion
- Design tokens, if a tool needs JSON instead of CSS: Format Module 2025.10 (stable Community Group report, not a W3C standard), `.tokens` files with `$value`/`$type` and `{group.token}` aliases: https://www.designtokens.org/tr/2025.10/format/
