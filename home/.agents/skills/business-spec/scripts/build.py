"""Build a TÀI LIỆU ĐẶC TẢ .docx (and its Markdown copy) from a content.py.

Usage: python3 build.py <content.py> <out.docx> [--pdf] [--prev <previous version .docx>]

Images are read from <content dir>/img: uc{N}_ucd.png, uc{N}_act.png (gen_diagrams.py)
and p_<name>.png (render_protos.py). The .md copy is written next to the .docx.
--prev also writes <out>_highlight.docx with the changes since that version in yellow (highlight.py).
"""
import importlib.util, os, re, shutil, struct, subprocess, sys, tempfile, zipfile
from xml.sax.saxutils import escape

HERE = os.path.dirname(os.path.abspath(__file__))
TPL = os.path.join(HERE, "..", "assets", "template")

FONT = '<w:rFonts w:ascii="Times New Roman" w:cs="Times New Roman" w:eastAsia="Times New Roman" w:hAnsi="Times New Roman"/>'
SZ = '<w:sz w:val="24"/><w:szCs w:val="24"/>'


def load(path):
    spec = importlib.util.spec_from_file_location("content", path)
    mod = importlib.util.module_from_spec(spec)
    sys.path.insert(0, os.path.dirname(os.path.abspath(path)))
    spec.loader.exec_module(mod)
    return mod


def r(text, b=False, i=None, color=None):
    rp = FONT
    if b:
        rp += '<w:b w:val="1"/><w:bCs w:val="1"/>'
    if i is not None:
        rp += f'<w:i w:val="{1 if i else 0}"/><w:iCs w:val="{1 if i else 0}"/>'
    if color:
        rp += f'<w:color w:val="{color}"/>'
    return f'<w:r><w:rPr>{rp}{SZ}</w:rPr><w:t xml:space="preserve">{escape(text)}</w:t></w:r>'


def rich(text):
    """**bold** spans inside a plain string."""
    parts = re.split(r"(\*\*[^*]+\*\*)", text)
    return "".join(r(s[2:-2], b=True) if s.startswith("**") else r(s) for s in parts if s)


def p(runs, jc=None, style=None, ind=None, after=None):
    pp = f'<w:pStyle w:val="{style}"/>' if style else ""
    if after is not None:
        pp += f'<w:spacing w:after="{after}" w:line="278" w:lineRule="auto"/>'
    if ind:
        pp += f'<w:ind w:left="{ind}" w:firstLine="0"/>'
    if jc:
        pp += f'<w:jc w:val="{jc}"/>'
    pp += f'<w:rPr>{FONT}{SZ}</w:rPr>'
    if runs and not runs.startswith("<w:r>"):
        runs = rich(runs)
    return f'<w:p><w:pPr>{pp}</w:pPr>{runs}</w:p>'


def h(text, level, jc=None):
    return p(r(text, i=False), style=f"Heading{level}", jc=jc)


def cell(w, paras, shade=None):
    tcp = f'<w:tcW w:w="{w}" w:type="dxa"/>'
    if shade:
        tcp += f'<w:shd w:fill="{shade}" w:val="clear"/>'
    return f'<w:tc><w:tcPr>{tcp}</w:tcPr>{"".join(paras) or p("")}</w:tc>'


def paras_of(c):
    if isinstance(c, (list, tuple)):
        return [p(str(x)) for x in c]
    return [p(str(c))]


def table(widths, header, rows, label_col=False):
    bd = "".join(f'<w:{s} w:color="000000" w:space="0" w:sz="4" w:val="single"/>'
                 for s in ("top", "left", "bottom", "right", "insideH", "insideV"))
    x = (f'<w:tbl><w:tblPr><w:tblW w:w="{sum(widths)}" w:type="dxa"/><w:jc w:val="center"/><w:tblBorders>{bd}</w:tblBorders>'
         '<w:tblLayout w:type="fixed"/><w:tblLook w:val="0400"/></w:tblPr><w:tblGrid>'
         + "".join(f'<w:gridCol w:w="{w}"/>' for w in widths) + '</w:tblGrid>')
    if header:
        x += '<w:tr><w:trPr><w:cantSplit w:val="0"/><w:tblHeader w:val="1"/></w:trPr>'
        x += "".join(cell(w, [p(r(t, b=True))], "d9e2f3") for w, t in zip(widths, header)) + '</w:tr>'
    for row in rows:
        x += '<w:tr><w:trPr><w:cantSplit w:val="0"/></w:trPr>'
        x += "".join(cell(w, c if isinstance(c, list) and c and c[0].startswith("<w:p>") else paras_of(c),
                          "ededed" if label_col and k == 0 else None)
                     for k, (w, c) in enumerate(zip(widths, row)))
        x += '</w:tr>'
    return x + '</w:tbl>'


images = []


def img(path, max_w_in=6.0, max_h_in=8.2):
    if not os.path.exists(path):
        sys.exit(f"missing image: {path}")
    with open(path, "rb") as f:
        pw, ph = struct.unpack(">II", f.read(24)[16:24])
    w_in, h_in = max_w_in, max_w_in * ph / pw
    if h_in > max_h_in:
        h_in, w_in = max_h_in, max_h_in * pw / ph
    cx, cy = int(w_in * 914400), int(h_in * 914400)
    n = len(images) + 1
    rid, fname, did = f"rIdImg{n}", f"img_{n:02d}.png", 100 + n
    images.append((rid, fname, path))
    return ('<w:p><w:pPr><w:jc w:val="center"/></w:pPr><w:r><w:drawing>'
            f'<wp:inline distB="114300" distT="114300" distL="114300" distR="114300"><wp:extent cx="{cx}" cy="{cy}"/>'
            f'<wp:effectExtent b="0" l="0" r="0" t="0"/><wp:docPr id="{did}" name="{fname}"/><a:graphic>'
            '<a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/picture"><pic:pic><pic:nvPicPr>'
            f'<pic:cNvPr id="{did}" name="{fname}"/><pic:cNvPicPr preferRelativeResize="0"/></pic:nvPicPr><pic:blipFill>'
            f'<a:blip r:embed="{rid}"/><a:srcRect b="0" l="0" r="0" t="0"/><a:stretch><a:fillRect/></a:stretch></pic:blipFill>'
            f'<pic:spPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="{cx}" cy="{cy}"/></a:xfrm><a:prstGeom prst="rect"/><a:ln/></pic:spPr>'
            '</pic:pic></a:graphicData></a:graphic></wp:inline></w:drawing></w:r></w:p>')


fig = [0]


def caption(text):
    fig[0] += 1
    return p(r(f"Hình {fig[0]}: {text}", i=True), jc="center")


def blocks(items):
    """Free blocks used by Part III and by Business Rules:
    ("p", text) | ("bullets", [text]) | ("table", header, widths, rows) | ("img", name, caption)."""
    out = []
    for b in items:
        if isinstance(b, str):
            out.append(p(b))
        elif b[0] == "p":
            out.append(p(b[1]))
        elif b[0] == "bullets":
            out += [p("• " + t, ind=360) for t in b[1]]
        elif b[0] == "table":
            out += [table(b[2], b[1], b[3]), p("")]
        elif b[0] == "img":
            out += [img(f"{IMG}/p_{b[1]}.png"), caption(b[2])]
    return out


def br_paras(brs):
    """Each BR: "text" | ("text", [bullet, ...]) | ("text", [bullet, ...], [block, ...]) where blocks
    follow blocks() (e.g. a table of notification milestones under the rule)."""
    out = []
    for j, br in enumerate(brs, 1):
        br = (br,) if isinstance(br, str) else tuple(br)
        out.append(p(f"BR-{j:02d}. {br[0]}", ind=360, after=120))
        out += [p("• " + s, ind=360, after=120) for s in (br[1] if len(br) > 1 else [])]
        out += blocks(br[2]) if len(br) > 2 else []
    return out


def build(C):
    tag = C.TAG
    body = [p(r(getattr(C, "TITLE", "TÀI LIỆU ĐẶC TẢ"), i=False), style="Heading1", jc="center"),
            p(r(C.SUBTITLE, b=True, i=True, color="444444"), jc="center"), p(""),
            h("Revision History", 2),
            table([1500, 1900, 4140, 1100], ["Date", "Name", "Changes", "Version"], C.REVISIONS),
            h("I. Requirements", 1), p(C.REQ_INTRO),
            table([700, 1500, 2600, 3840], ["STT", "Actors", "Requirement name", "Description"],
                  [(str(i), a, n, d) for i, (a, n, d) in enumerate(C.REQS, 1)]),
            h("II. Đặc tả tính năng", 1)]
    for i, uc in enumerate(C.UCS, 1):
        s = uc["spec"]
        body += [h(f"[{tag}] UC{i} - {uc['name']}", 2), h("Use case diagram", 3), img(f"{IMG}/uc{i}_ucd.png", 5.4),
                 h("Use case Specification", 3)]
        rows = [
            ("Description", [p(s["desc"])]),
            ("Actor", [p(s["actor"])]),
            ("Pre-Conditions", [p("- " + t) for t in s["pre"]]),
            ("Trigger", [p(s["trigger"])]),
            ("Post-Conditions", [p("- " + t) for t in s["post"]]),
            ("Main flow", [p(f"{k}. {t}") for k, t in enumerate(s["main"], 1)]),
            ("Alternative flow", [p(t) for t in s["alt"]] or [p("Không có")]),
            ("Exception flow", [p(t) for t in s["exc"]] or [p("Không có")]),
            ("Non-functional Requirement", [p("- " + t) for t in s["nfr"]] or [p("Không có")]),
        ]
        rows.insert(0, ("Use case name", [p(uc["name"])]))
        spec_tbl = table([1635, 7005], None, [([p(r(k, b=True))], v) for k, v in rows], label_col=True)
        body += [spec_tbl, h("Activity diagram", 3), img(f"{IMG}/uc{i}_act.png", 5.6, 8.0), h("Prototype", 3)]
        if uc.get("protos"):
            for name, cap in uc["protos"]:
                body += [img(f"{IMG}/p_{name}.png", 6.0, 8.0), caption(cap)]
        else:
            body.append(p(uc["proto_note"]))
        body += [h("Business Rules", 3)] + br_paras(uc["brs"]) + [h("Validation", 3)]
        if uc.get("val"):
            body.append(table([600, 2000, 1100, 1900, 3040], ["STT", "Thông tin", "Required", "Data Type", "Chi tiết"],
                              [(str(k), n, rq, t, list(det) if isinstance(det, (list, tuple)) else [det])
                               for k, (n, rq, t, det) in enumerate(uc["val"], 1)]))
        else:
            body.append(p(uc.get("val_note", "Use case không có thông tin do người dùng nhập.")))
    body.append(h("III. Quy tắc chung", 1))
    for title, items in C.COMMON:
        body += [h(title, 2)] + blocks(items)
    body += [h("IV. Yêu cầu an toàn thông tin", 1), table([1000, 1400, 6240], ["Mã", "Nhóm", "Yêu cầu"], C.SECURITY),
             h("V. Yêu cầu phi chức năng", 1), table([2000, 6640], ["Nhóm", "Yêu cầu"], C.NFR)]
    return body


def package(body, out):
    with tempfile.TemporaryDirectory() as tmp:
        pkg = os.path.join(tmp, "pkg")
        shutil.copytree(TPL, pkg)
        os.makedirs(f"{pkg}/word/media", exist_ok=True)
        for rid, fname, path in images:
            shutil.copy(path, f"{pkg}/word/media/{fname}")
        doc = open(f"{TPL}/word/document.xml").read()
        start = doc.index("<w:body>") + len("<w:body>")
        doc = doc[:start] + "".join(body) + doc[doc.rindex("<w:sectPr"):]
        open(f"{pkg}/word/document.xml", "w").write(doc)
        rels = open(f"{TPL}/word/_rels/document.xml.rels").read().replace("</Relationships>", "".join(
            f'<Relationship Id="{rid}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image" Target="media/{fname}"/>'
            for rid, fname, _ in images) + "</Relationships>")
        open(f"{pkg}/word/_rels/document.xml.rels", "w").write(rels)
        if os.path.exists(out):
            os.remove(out)
        with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
            z.write(f"{pkg}/[Content_Types].xml", "[Content_Types].xml")
            for root, _, files in os.walk(pkg):
                for f in files:
                    arc = os.path.relpath(os.path.join(root, f), pkg)
                    if arc != "[Content_Types].xml":
                        z.write(os.path.join(root, f), arc)


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    content, out = sys.argv[1], os.path.abspath(sys.argv[2])
    IMG = os.path.join(os.path.dirname(os.path.abspath(content)), "img")
    package(build(load(content)), out)
    stem = os.path.splitext(out)[0]
    base = os.path.basename(stem)
    subprocess.run(["pandoc", os.path.basename(out), "-t", "gfm", "--extract-media", f"{base}_md", "-o", f"{base}.md"],
                   check=True, cwd=os.path.dirname(out))
    outputs = [out]
    if "--prev" in sys.argv:
        from highlight import main as highlight
        hl = f"{stem}_highlight.docx"
        highlight(sys.argv[sys.argv.index("--prev") + 1], out, hl)
        outputs.append(hl)
    if "--pdf" in sys.argv:
        subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", os.path.dirname(out), *outputs],
                       check=True, stdout=subprocess.DEVNULL)
    print(out, f"{stem}.md", f"{len(images)} images, {fig[0]} figures")
