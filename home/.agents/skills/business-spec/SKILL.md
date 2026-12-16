---
name: business-spec
description: Writes or updates a business specification (tài liệu nghiệp vụ / TÀI LIỆU ĐẶC TẢ) in the team's fixed template - Revision History, Requirements, one section per use case with diagrams, prototype, Business Rules and Validation - as .docx plus Markdown. Use when the User asks for a tài liệu nghiệp vụ, tài liệu đặc tả, spec or specification document, or to add a version to one.
---

# Business specification

One template for any product or client. A spec is **content.py** (all text, as Python data) rendered by this skill's scripts onto the template Word package in `assets/template`: Times New Roman 12, blue heading styles, black-bordered tables with `d9e2f3` header rows and `ededed` label cells. Never hand-format a Word file; change `content.py` and rebuild.

Scripts live in `~/.agents/skills/business-spec/scripts` (`$K` below). Tools: python3, google-chrome, pandoc, soffice, pdftoppm, `uv` (Pillow).

## Document shape

Fixed, in this order. Every heading text below is literal.

1. `TÀI LIỆU ĐẶC TẢ`, then the subtitle (product - one-line purpose).
2. `Revision History`: Date `dd/mm/yyyy` | Name without diacritics | Changes | Version.
3. `I. Requirements`: the intro sentence (names what Parts III-V hold), then STT | Actors | Requirement name | Description, one row per UC.
4. `II. Đặc tả tính năng`: per UC `[TAG] UCn - <name>` with six sub-headings: `Use case diagram`, `Use case Specification`, `Activity diagram`, `Prototype`, `Business Rules`, `Validation`.
5. `III. Quy tắc chung`: `III.n.` sections of rules shared by several UCs (support matrix, modes, states, Activity Log `AL-nn`, email `EM-nn`, ...).
6. `IV. Yêu cầu an toàn thông tin`: Mã `SEC-nn` | Nhóm | Yêu cầu.
7. `V. Yêu cầu phi chức năng`: Nhóm | Yêu cầu.

`references/example/content.py` is a complete worked UC for a fictional product, in the target wording, with every field annotated; read it before writing content.

## Voice

Mirror the BA. The reader is a BA, PM, tester or manager, not an engineer.

- Write what the product's user sees and does. For a customer-facing product that means the screens and API behaviour only: no internal components, service or code names, endpoints, JSON, error codes, storage design. An internal tool may name the systems its users touch (a shared sheet, a chat channel, the database that is the source of truth).
- Never cite internal working references: MR or issue numbers, branches, commits, internal task trackers or agent tools, the AI that drafted it, local paths. State status in product terms.
- State each product rule in its product form ("phòng hội trường chỉ do Quản trị viên đặt"), even when the implementation enforces it differently.
- Main flow: numbered steps, one actor action each, subject first (`Người dùng ...`, `Hệ thống ...`). UI labels in straight quotes exactly as on screen (`"Cập nhật"`). Actors by role: `Khách hàng`, `Admin`, `System`.
- Alternative and Exception flow: `<step><letter>. <condition> → <outcome>`, the step number pointing at the Main flow step it branches from; `7a/8a/9a.` when one exception covers several steps. Exceptions say what the screen shows and that the API returns an error, and end with `kết thúc luồng` when the flow stops.
- Pre-/Post-Conditions and the UC's Non-functional Requirement: short phrases, no final period; numbers with `≤`.
- Business Rules: numbered `BR-01`... per UC, full sentences with a period. Cross-reference as `(mục III.4)`, `(UC8)`, `(UC1 - BR-13)`.
- Validation: Required is `X` or empty; Data Type in English (Text, Number, Dropdown, Radio, Checkbox, Email, URL, Date, Label); Chi tiết one constraint per line. A UC with no user input uses the default sentence.
- Prototype: one image per screen or state, captioned by what it shows. A background UC gets a `proto_note` saying where its result appears.
- Plain dash `-`, never an em dash. Keep sentences short; semicolons only where the BA uses them (lists inside one cell or one revision entry).

## New spec

1. **Scope.** From the User's brief, draft the subtitle, TAG, actors and the Requirements table (one row per UC). Show it to the User and get the UC list approved before writing any UC. Ask about what you cannot know (product and its users, actors, limits, product rules, the author name for Revision History); mark nothing as assumed in the document itself.
2. **Working folder.** Use `<specs folder>/<YYYYMMDD>_<Product>/` outside any git repo (ask once where the User keeps specs). Copy `references/example/` into it. File name: `<YYYYMMDD>_<Product>_specification_v1.0.docx`, with any prefix the client's naming uses. The date is the creation date and stays the same across versions.
3. **Content.** Write `content.py` for every UC and Parts III-V. Done when each UC has all fields filled, every Exception/Alternative step number exists in its Main flow, every `mục III.n` and `UCn` reference resolves, and the Requirements rows match `UCS` one-to-one.
4. **Diagrams.** `python3 $K/gen_diagrams.py <dir>/content.py`, then open every `img/uc*_*.png`. Done when no box, label or arrow overlaps and every lane is used. Fix by moving nodes to other rows or lanes, or `side` / `back` edges.
5. **Prototypes.** One `protos/<name>.html` per `protos` entry, mirroring the real product's screens (its menu, colours, components; ask for a screenshot when you have none, and use a neutral web-app layout like the example only for a product with no UI yet) with the new or changed area framed in a 2px `#1a73e8` border; `<body style="width:NNNpx">` sets the width. `uv run -q --with pillow python $K/render_protos.py <dir>/content.py`, then open every `img/p_*.png`. Done when text is legible and nothing is clipped.
6. **Build.** `python3 $K/build.py <dir>/content.py <dir>/<file>.docx --pdf` writes the .docx, the .md copy (with `<file>_md/` images) and a PDF. Render pages with `pdftoppm -r 60 -png <file>.pdf <dir>/pg` and look at every page. Done when every page matches the template and `grep -nEi 'MR ?!|#[0-9]|claude|branch|commit|/home/|/data/|/Users/' <file>.md` finds nothing.
7. **Deliver** the .docx and .md paths (and the highlight .docx for a new version). Keep `content.py`, `protos/` and `img/` beside them: they are the source of the next version.

## New version

Every new version ships two files: `<name>_v<X.Y>.docx` and `<name>_v<X.Y>_highlight.docx`, the same document with what changed since the previous version highlighted yellow (whole changed paragraphs and table cells, the new Revision History row, the caption of a changed image or the heading above an uncaptioned one; deletions are not shown). The previous version's files stay.

- **Spec built by this skill** (has `content.py`): edit `content.py`, append one REVISIONS row (today, User's name, changes, version + 0.1), then `python3 $K/build.py <dir>/content.py <dir>/<name>_v<X.Y>.docx --pdf --prev <dir>/<name>_v<previous>.docx`, which also writes the highlight copy. Rerun the checks of steps 4-6 for what changed.
- **Spec written by hand** (only a .docx): edit that .docx in place, keeping its formatting, with the `docx` skill; append the revision row the same way and save as the next version. Read several sections and the whole Revision History first and match their length and generality: change what the request changes, add no overview or technical detail. Then `python3 $K/highlight.py <previous>.docx <new>.docx` writes the highlight copy.

Done when the highlight copy's PDF shows yellow on every change listed in the new Revision History row and nowhere else; a paragraph highlighted with no listed change means an unintended edit or a missing entry in Changes.

The Changes cell lists the changes in product terms, separated by `;`, each naming the UC or section it touches in parentheses, as in the example's REVISIONS.
