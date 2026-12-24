# Taste profile

What the user has liked and turned down, with evidence. Read it before proposing a direction; add a dated line whenever they pick, reject or correct something. Each rule is either General (every project) or belongs to one project; record a new lesson in the narrowest scope the evidence supports.

## Settled: general

- **Personality over default.** A plain, framework-default UI reads as "not pretty" to them; the first thing they asked of syncem's working UI was to make it beautiful.
- **Choose from real variants.** They decide by looking at 2-4 rendered options side by side, not by reading descriptions. They pick one and drop the rest; they do not want a blend.
- **Two color families.** Neutral surfaces plus at most two color families: a calm one for action, selection and ok, a hot one for warning and danger. One accent element per view. Exception: a monitoring screen may use a status set (online, degraded, offline, recovering), each color always paired with a word or shape and used for nothing else.
- **Vietnamese UI by default.** UI copy in Vietnamese unless the project is clearly for others (a public README stays English). Every font must carry the Vietnamese subset. The tone follows the product: casual for a personal tool, formal for an operations or government product.
- **Technical terms stay technical.** Keep established terms (relay, pairing code, Funnel, TLS) instead of coined Vietnamese translations ("điểm hẹn" was rejected).
- **Less text, show less at once.** No how-to paragraphs on everyday screens; advanced setup keeps its full instructions. Sections expand or open a dialog instead of all showing at once. Navigation stays pinned while scrolling.
- **Main job first.** The first screen serves the product's primary job; secondary flows never crowd it.
- **Model the real flow.** A concept that does not match who does what in the real business (a role, a status, a level) is removed, not restyled.
- **Pixel-strict and scored.** Clipped glyphs, overlaps, misalignment and stale caches are bugs. They want the UI scored before and after, out of 10, with evidence for each deduction.

## Settled: syncem (personal file sync, phone first)

- **Phone first.** The main client is an iPhone. Native gestures, the share sheet and safe areas matter.
- **Casual copy** ("Vào thôi", "lấy file nè").
- **Light, warm and playful** beat dark and techy: from three variants they picked **Notebook** over Pixel Paper and Arcade.

## Open

- Notebook is the syncem look, not yet their personal favourite. Keep exploring: each new project is a chance to show a direction they have not seen.
- **Dream reference: Infinitary** (getinfinitary.com, design system in github.com/infinitary-labs/infinitary-apps `.claude/skills/infinitary-design/`): dark deep-space base, one ice-cyan accent plus an ember family for hot things, emptiness as a feature, complexity hidden, explanations drawn instead of written. Their dream is dark while syncem went light; offer both until a pick settles it.
- Untested directions worth offering next: editorial/print, soft neo-brutalism, warm minimal, clay/3D-light, risograph.

## Evidence log

- 2026-12-05 syncem: asked for a prettier UI, chose Cyberpunk Glassmorphism, then switched to a sketchy hand-drawn brief (dashboard on notebook paper, muted blues/grays/yellows, vivid accents, draw-in and wobble motion, marker hover, hand-drawn tabs, casual but readable numbers, Notion-like hierarchy).
- 2026-12-05 syncem: of variants A Notebook, B Pixel Paper, C Arcade, picked A; said it is not yet their full personal favourite.
- 2026-12-05 syncem: liked the Notebook README banner (phone and laptop doodles around a taped card).
- 2026-12-05 syncem settings: asked for icons and animation per section, sections that expand or open a dialog instead of all shown (especially Access advanced), the Machines tab as a clickable diagram separating control, members and relays with copyable fields, and sticky tabs and path.
- 2026-12-05 syncem settings: corrected "điểm hẹn" to "relay" (be more technical), asked for less instruction text, and flagged "máy này" as wrong when viewed from a phone (it means the node serving the page; now "đang kết nối").
- 2026-12-05 syncem settings: after the text cut, asked to bring back the full instructions on the Access tab, since that part is advanced.
- 2026-12-22: named Infinitary as "my dream" and syncem as a reference; their three concerns for every UI: taste between layout, requirements and color; must-have app states (lost connection, loading); and "show don't tell" (no text on every element, no instructions everywhere).
- 2026-12-22: moved "at most two color families" from the checklist to their own taste, with the monitoring status-set exception.
