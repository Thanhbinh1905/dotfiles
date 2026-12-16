"""SVG generators for use case and swimlane activity diagrams, styled after the template."""
from html import escape

FONT = "Roboto, 'Segoe UI', Arial, sans-serif"
KIND = {
    "actor": ("#eef0fd", "#8b85e8", "#2e1f8a"),
    "sys": ("#eaf2fe", "#7aaef5", "#0b3d91"),
    "ext": ("#fff5e6", "#f0b45a", "#8a4b00"),
    "ok": ("#eaf6ec", "#7cc68a", "#1b6b2a"),
    "err": ("#fdeeee", "#f2a0a0", "#a8131e"),
    "term": ("#f2f2f2", "#bdbdbd", "#222222"),
    "dec": ("#eaf2fe", "#7aaef5", "#0b3d91"),
}
LANE_W, ROW_H, HEAD = 360, 150, 80
NODE_W, NODE_H, DEC_W, DEC_H, TERM_W, TERM_H = 280, 80, 240, 110, 170, 48


def _text(x, y, s, size=17, weight=400, color="#222", anchor="middle"):
    return (f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="{size}" font-weight="{weight}" '
            f'fill="{color}" text-anchor="{anchor}">{escape(s)}</text>')


def _wrap(s, n):
    words, lines, cur = s.split(), [], ""
    for w in words:
        if len(cur) + len(w) + 1 > n and cur:
            lines.append(cur)
            cur = w
        else:
            cur = (cur + " " + w).strip()
    if cur:
        lines.append(cur)
    return lines


def activity(lanes, nodes, edges):
    """lanes: [name]; nodes: {id: (lane, row, kind, title, sub)}; edges: [(src, dst, label, mode)]
    mode: 'down' (default), 'side' (horizontal from side), 'back' (loop up on the right)."""
    rows = max(n[1] for n in nodes.values()) + 1
    W, H = LANE_W * len(lanes) + 40, HEAD + rows * ROW_H + 40
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
           f'<rect width="{W}" height="{H}" fill="#ffffff"/>',
           '<defs><marker id="a" markerUnits="userSpaceOnUse" markerWidth="16" markerHeight="16" refX="15" refY="8" orient="auto">'
           '<path d="M0,1 L15,8 L0,15 z" fill="#8a8a8a"/></marker></defs>']
    for i, name in enumerate(lanes):
        cx = 20 + LANE_W * i + LANE_W / 2
        out.append(_text(cx, 50, name, 21, 700, "#222"))
        if i:
            x = 20 + LANE_W * i
            out.append(f'<line x1="{x}" y1="30" x2="{x}" y2="{H-10}" stroke="#d0d0d0" stroke-dasharray="5,5"/>')
    out.append(f'<line x1="20" y1="{HEAD}" x2="{W-20}" y2="{HEAD}" stroke="#e3e3e3"/>')

    geo = {}
    for nid, (lane, row, kind, title, sub) in nodes.items():
        cx = 20 + LANE_W * lane + LANE_W / 2
        cy = HEAD + row * ROW_H + ROW_H / 2 + 10
        if kind == "term":
            w, h = TERM_W, TERM_H
        elif kind == "dec":
            w, h = DEC_W, DEC_H
        else:
            w, h = NODE_W, NODE_H
        geo[nid] = (cx, cy, w, h, kind)

    def side_pt(nid, toward_x):
        cx, cy, w, h, _ = geo[nid]
        return (cx + w / 2, cy) if toward_x > cx else (cx - w / 2, cy)

    for src, dst, label, mode in edges:
        sx, sy, sw, sh, _ = geo[src]
        tx, ty, tw, th, _ = geo[dst]
        pts = []
        if mode == "side":
            a = side_pt(src, tx)
            b = side_pt(dst, sx)
            pts = [a, b] if abs(a[1] - b[1]) < 1 else [a, (b[0], a[1]), b]
            if abs(a[1] - b[1]) >= 1:
                pts = [a, ((a[0] + b[0]) / 2, a[1]), ((a[0] + b[0]) / 2, b[1]), b]
            lx, ly = a[0] + (20 if tx > sx else -20), a[1] - 10
            anchor = "start" if tx > sx else "end"
        elif mode == "left":
            a = (sx - sw / 2, sy)
            b = (tx - tw / 2, ty)
            xo = 20 + LANE_W * nodes[src][0] + 14
            pts = [a, (xo, a[1]), (xo, b[1]), b]
            lx, ly, anchor = xo + 4, a[1] - 10, "start"
        elif mode == "back":
            a = (sx + sw / 2, sy)
            b = (tx + tw / 2, ty)
            xo = max(sx + sw / 2, tx + tw / 2) + 40
            pts = [a, (xo, a[1]), (xo, b[1]), b]
            lx, ly, anchor = xo + 6, (a[1] + b[1]) / 2, "start"
        else:
            a = (sx, sy + sh / 2)
            b = (tx, ty - th / 2)
            if abs(sx - tx) < 1:
                pts = [a, b]
            else:
                ym = b[1] - 28
                pts = [a, (sx, ym), (tx, ym), b]
            lx, ly, anchor = sx + 14, a[1] + 24, "start"
        d = "M" + " L".join(f"{x:.0f},{y:.0f}" for x, y in pts)
        out.append(f'<path d="{d}" fill="none" stroke="#8a8a8a" stroke-width="2.2" marker-end="url(#a)"/>')
        if label:
            out.append(_text(lx, ly, label, 15, 400, "#444", anchor))

    for nid, (cx, cy, w, h, kind) in geo.items():
        fill, stroke, color = KIND[kind]
        title, sub = nodes[nid][3], nodes[nid][4]
        if kind == "term":
            out.append(f'<rect x="{cx-w/2}" y="{cy-h/2}" width="{w}" height="{h}" rx="{h/2}" fill="{fill}" stroke="{stroke}" stroke-width="1.6"/>')
            out.append(_text(cx, cy + 6, title, 18, 700, color))
            continue
        if kind == "dec":
            out.append(f'<polygon points="{cx},{cy-h/2} {cx+w/2},{cy} {cx},{cy+h/2} {cx-w/2},{cy}" fill="{fill}" stroke="{stroke}" stroke-width="1.8"/>')
            lines = _wrap(title, 20)
            y0 = cy - (len(lines) - 1) * 10 + 6
            for i, ln in enumerate(lines):
                out.append(_text(cx, y0 + i * 20, ln, 15.5, 400, color))
            continue
        out.append(f'<rect x="{cx-w/2}" y="{cy-h/2}" width="{w}" height="{h}" rx="6" fill="{fill}" stroke="{stroke}" stroke-width="1.6"/>')
        tl = _wrap(title, 28)
        sl = _wrap(sub, 34) if sub else []
        total = len(tl) * 22 + len(sl) * 20
        y = cy - total / 2 + 16
        for ln in tl:
            out.append(_text(cx, y, ln, 17.5, 700, color))
            y += 22
        for ln in sl:
            out.append(_text(cx, y, ln, 15, 400, color))
            y += 20
    out.append("</svg>")
    return "\n".join(out), W, H


def usecase(actors, system, cases, links, rels):
    """actors: [(id, name)]; cases: [(id, name, main)]; links: [(actor, case)]; rels: [(from, to, label)]"""
    linked = {c for _, c in links}
    targets = {b for _, b, l in rels if "include" in l}
    colA = [c for c in cases if c[0] in linked and c[0] not in targets]
    colB = [c for c in cases if c not in colA]
    right_actors = [a for a in actors if all(c in [x[0] for x in colB] for aa, c in links if aa == a[0]) and any(aa == a[0] for aa, _ in links)]
    left_actors = [a for a in actors if a not in right_actors]
    rows = max(len(colA), len(colB), 1)
    bx, by = 250, 20
    bw = 840 if colB else 420
    W = bx + bw + (250 if right_actors else 30)
    BH = max(200, 90 + rows * 95, 40 + max(len(left_actors), len(right_actors)) * 200)
    H = BH + 50
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
           f'<rect width="{W}" height="{H}" fill="#ffffff"/>',
           '<defs><marker id="o" markerUnits="userSpaceOnUse" markerWidth="16" markerHeight="16" refX="14" refY="8" orient="auto">'
           '<path d="M0,1 L14,8 L0,15" fill="none" stroke="#777" stroke-width="1.6"/></marker></defs>']
    out.append(f'<rect x="{bx}" y="{by}" width="{bw}" height="{BH}" rx="14" fill="#fafbfc" stroke="#cfd6de" stroke-width="1.6"/>')
    out.append(_text(bx + 18, by + 30, system, 17, 700, "#333", "start"))
    RX, RY = 150, 32
    cpos = {}
    def place(col, cx):
        n = len(col)
        top = by + 50 + (BH - 50 - n * 95) / 2 + 47
        for i, (cid, name, main) in enumerate(col):
            cpos[cid] = (cx, top + i * 95, name, main)
    place(colA, bx + 200)
    place(colB, bx + 610)
    labels = []
    for a, b, label in rels:
        x1, y1 = cpos[a][:2]
        x2, y2 = cpos[b][:2]
        import math
        dx, dy = x2 - x1, y2 - y1
        d = math.hypot(dx, dy) or 1
        def edge(cx, cy, ux, uy):
            t = 1 / math.sqrt((ux / RX) ** 2 + (uy / RY) ** 2)
            return cx + ux * t, cy + uy * t
        sx, sy = edge(x1, y1, dx / d, dy / d)
        ex, ey = edge(x2, y2, -dx / d, -dy / d)
        if abs(dx) < 1:
            sx, sy, ex, ey = x1 + 60, y1 + (RY - 4 if dy > 0 else -RY + 4), x2 + 60, y2 + (-RY + 4 if dy > 0 else RY - 4)
        out.append(f'<line x1="{sx:.0f}" y1="{sy:.0f}" x2="{ex:.0f}" y2="{ey:.0f}" stroke="#777" stroke-width="1.6" stroke-dasharray="7,5" marker-end="url(#o)"/>')
        mx, my = (sx + ex) / 2, (sy + ey) / 2
        labels.append((mx, my, label))
    for cid, (cx, cy, name, main) in cpos.items():
        fill, stroke = ("#d7e8fd", "#6fa4ee") if main else ("#eef1f5", "#b8c2cd")
        out.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{RX}" ry="{RY}" fill="{fill}" stroke="{stroke}" stroke-width="1.6"/>')
        lines = _wrap(name, 30)
        y0 = cy + 6 - (len(lines) - 1) * 10
        for i, ln in enumerate(lines):
            out.append(_text(cx, y0 + i * 20, ln, 16, 500 if main else 400, "#1d2b3a"))
    for mx, my, label in labels:
        out.append(f'<rect x="{mx-40}" y="{my-22}" width="80" height="20" rx="4" fill="#ffffff" fill-opacity="0.9"/>')
        out.append(_text(mx, my - 7, label, 14, 400, "#555"))
    apos = {}
    placed = [(a, 110, i, len(left_actors)) for i, a in enumerate(left_actors)] + \
             [(a, bx + bw + 125, i, len(right_actors)) for i, a in enumerate(right_actors)]
    for (aid, name), ax, i, na in placed:
        ay = by + BH / 2 - 20 + (i - (na - 1) / 2) * 200
        apos[aid] = (ax, ay)
        out.append(f'<circle cx="{ax}" cy="{ay-30}" r="14" fill="#fff" stroke="#333" stroke-width="2"/>')
        out.append(f'<line x1="{ax}" y1="{ay-16}" x2="{ax}" y2="{ay+22}" stroke="#333" stroke-width="2"/>')
        out.append(f'<line x1="{ax-22}" y1="{ay}" x2="{ax+22}" y2="{ay}" stroke="#333" stroke-width="2"/>')
        out.append(f'<line x1="{ax}" y1="{ay+22}" x2="{ax-18}" y2="{ay+50}" stroke="#333" stroke-width="2"/>')
        out.append(f'<line x1="{ax}" y1="{ay+22}" x2="{ax+18}" y2="{ay+50}" stroke="#333" stroke-width="2"/>')
        out.append(_text(ax, ay + 76, name, 16, 400, "#222"))
    for aid, cid in links:
        ax, ay = apos[aid]
        cx, cy = cpos[cid][:2]
        if ax > cx:
            out.append(f'<line x1="{ax-30}" y1="{ay}" x2="{cx+RX}" y2="{cy}" stroke="#9aa3ad" stroke-width="1.6"/>')
        else:
            out.append(f'<line x1="{ax+30}" y1="{ay}" x2="{cx-RX}" y2="{cy}" stroke="#9aa3ad" stroke-width="1.6"/>')
    out.append("</svg>")
    return "\n".join(out), W, H
