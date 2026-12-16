"""Write a copy of a new spec version with what changed since the previous version highlighted yellow.

Usage: python3 highlight.py <prev.docx> <new.docx> [<out.docx>]   (default out: <new>_highlight.docx)

The team's convention: a whole paragraph (or table-cell paragraph) is highlighted when its text is new
or changed; deletions are not shown. Images carry no highlight, so a new or changed image highlights
its "Hình N:" caption, or the heading just above it when it has no caption (UC diagrams).
Works on any .docx, built by this skill or written by hand.
"""
import difflib, hashlib, os, re, shutil, sys, tempfile, zipfile

PARA = re.compile(r"<w:p\b[^>]*>.*?</w:p>", re.S)
RUN_OPEN = re.compile(r"<w:r\b[^>]*>")
# rPr children that must come after <w:highlight> (ECMA-376 CT_RPr order)
AFTER_HL = re.compile(r"<w:(?:u|effect|bdr|shd|fitText|vertAlign|rtl|cs|em|lang|eastAsianLayout|specVanish|oMath)\b")
CAPTION = re.compile(r"^Hình\s*\d+\s*[:.]\s*")


def text(p):
    t = "".join(re.findall(r"<w:t(?:\s[^>]*)?>([^<]*)</w:t>", p))
    return CAPTION.sub("Hình: ", " ".join(t.split()))


def read(path):
    with zipfile.ZipFile(path) as z:
        doc = z.read("word/document.xml").decode("utf-8")
        rels = z.read("word/_rels/document.xml.rels").decode("utf-8")
        targets = dict(re.findall(r'<Relationship\b[^>]*?Id="([^"]+)"[^>]*?Target="([^"]+)"', rels))
        targets.update({i: t for t, i in re.findall(r'<Relationship\b[^>]*?Target="([^"]+)"[^>]*?Id="([^"]+)"', rels)})
        hashes = {}
        for rid, target in targets.items():
            name = "word/" + target.lstrip("/").removeprefix("word/")
            if "media/" in name and name in z.namelist():
                hashes[rid] = hashlib.sha256(z.read(name)).hexdigest()
    return doc, hashes


def image_hashes(p, hashes):
    return [hashes[r] for r in re.findall(r'r:embed="([^"]+)"', p) if r in hashes]


def mark(p):
    """Add a yellow highlight to every text run of paragraph p."""
    out, pos = [], 0
    for m in RUN_OPEN.finditer(p):
        end = p.find("</w:r>", m.end())
        run = p[m.start():end]
        if "<w:t" in run and "w:highlight" not in run:
            if "<w:rPr>" in run:
                s, e = run.index("<w:rPr>"), run.index("</w:rPr>")
                rpr = run[s:e]
                a = AFTER_HL.search(rpr)
                k = s + (a.start() if a else len(rpr))
                run = run[:k] + '<w:highlight w:val="yellow"/>' + run[k:]
            else:
                o = len(m.group(0))
                run = run[:o] + '<w:rPr><w:highlight w:val="yellow"/></w:rPr>' + run[o:]
        out.append(p[pos:m.start()] + run)
        pos = end
    return "".join(out) + p[pos:]


def main(prev, new, out):
    pdoc, phash = read(prev)
    ndoc, nhash = read(new)
    old_imgs = set(phash.values())
    paras = list(PARA.finditer(ndoc))
    hl = set()

    # Align the non-empty paragraph texts of both versions in document order; whatever the new
    # version inserts or replaces is a change.
    old_t = [t for t in map(text, PARA.findall(pdoc)) if t]
    new_i = [i for i, m in enumerate(paras) if text(m.group(0))]
    new_t = [text(paras[i].group(0)) for i in new_i]
    for op, _, _, j1, j2 in difflib.SequenceMatcher(None, old_t, new_t, autojunk=False).get_opcodes():
        if op in ("replace", "insert"):
            hl.update(new_i[j1:j2])

    for i, m in enumerate(paras):
        p = m.group(0)
        if any(h not in old_imgs for h in image_hashes(p, nhash)):
            nxt = next((j for j in range(i + 1, min(i + 3, len(paras))) if text(paras[j].group(0))), None)
            if nxt is not None and text(paras[nxt].group(0)).startswith("Hình"):
                hl.add(nxt)
            else:
                prv = next((j for j in range(i - 1, -1, -1) if text(paras[j].group(0))), None)
                if prv is not None:
                    hl.add(prv)

    pieces, pos = [], 0
    for i, m in enumerate(paras):
        pieces.append(ndoc[pos:m.start()])
        pieces.append(mark(m.group(0)) if i in hl else m.group(0))
        pos = m.end()
    pieces.append(ndoc[pos:])

    with tempfile.TemporaryDirectory() as tmp:
        tmp_out = os.path.join(tmp, "out.docx")
        with zipfile.ZipFile(new) as zin, zipfile.ZipFile(tmp_out, "w", zipfile.ZIP_DEFLATED) as zout:
            for item in zin.infolist():
                data = "".join(pieces).encode("utf-8") if item.filename == "word/document.xml" else zin.read(item.filename)
                zout.writestr(item, data)
        shutil.move(tmp_out, out)
    print(out, f"{len(hl)} paragraphs highlighted")


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    new = sys.argv[2]
    main(sys.argv[1], new, sys.argv[3] if len(sys.argv) > 3 else os.path.splitext(new)[0] + "_highlight.docx")
