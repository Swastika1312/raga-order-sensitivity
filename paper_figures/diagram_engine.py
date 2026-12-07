"""Tiny layout engine: one spec -> draw.io (mxGraph) XML + matplotlib preview (PNG/PDF).

Spec units are draw.io pixels.  A node label is a list of lines; line 0 is the bold title.
"""
import html, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
from matplotlib import font_manager as fm

for f in fm.findSystemFonts():
    if "texgyretermes" in f.lower():
        fm.fontManager.addfont(f)
plt.rcParams.update({"font.family": ["TeX Gyre Termes", "STIXGeneral", "DejaVu Serif"], "mathtext.fontset": "stix"})

# pastel fills with matching strokes (tints of the validated categorical hues)
PAL = {
    "data":   ("#dce9f8", "#2a78d6"),
    "model":  ("#fbe1d5", "#eb6834"),
    "pert":   ("#d4f0e5", "#1baf7a"),
    "metric": ("#fcedc7", "#c98500"),
    "loss":   ("#f9e0ea", "#d55181"),
    "neutral": ("#f4f3ef", "#8a8984"),
    "white":  ("#ffffff", "#8a8984"),
    "group":  ("#fbfbf9", "#c9c8c3"),
}
INK = "#0b0b0b"
import re
def _mpl(t):
    return re.sub(r"ℒ_(\w+)", lambda m: r"$\mathcal{L}_{\mathrm{%s}}$" % m.group(1), t).replace("ℒ", r"$\mathcal{L}$")
def _web(t):
    return re.sub(r"ℒ_(\w+)", r"ℒ<sub>\1</sub>", html.escape(t))


class Diagram:
    def __init__(self, name, width, height):
        self.name, self.W, self.H = name, width, height
        self.nodes, self.groups, self.edges, self.texts = {}, [], [], []

    def node(self, nid, x, y, w, h, lines, kind="neutral", fs=11, rounded=True, dashed=False, align="center"):
        self.nodes[nid] = dict(x=x, y=y, w=w, h=h, lines=lines, kind=kind, fs=fs, rounded=rounded,
                               dashed=dashed, align=align)

    def group(self, x, y, w, h, title, kind="group", fs=11, talign="left"):
        self.groups.append(dict(x=x, y=y, w=w, h=h, title=title, kind=kind, fs=fs, talign=talign))

    def text(self, x, y, w, h, s, fs=10, italic=False, color=INK, align="center"):
        self.texts.append(dict(x=x, y=y, w=w, h=h, s=s, fs=fs, italic=italic, color=color, align=align))

    def edge(self, a, b, sa="right", sb="left", label=None, pts=None, dashed=False, color="#52514e"):
        self.edges.append(dict(a=a, b=b, sa=sa, sb=sb, label=label, pts=pts or [], dashed=dashed, color=color))

    # ------------------------------------------------------------------ geometry helpers
    def port(self, nid, side, frac=0.5):
        n = self.nodes[nid]
        if side == "right":
            return n["x"] + n["w"], n["y"] + n["h"] * frac
        if side == "left":
            return n["x"], n["y"] + n["h"] * frac
        if side == "top":
            return n["x"] + n["w"] * frac, n["y"]
        return n["x"] + n["w"] * frac, n["y"] + n["h"]

    # ------------------------------------------------------------------ draw.io
    def to_drawio(self, path):
        cells, k = [], [2]

        def nid():
            k[0] += 1
            return f"c{k[0]}"

        ids = {}
        for g in self.groups:
            fill, stroke = PAL[g["kind"]]
            st = (f"rounded=1;arcSize=4;whiteSpace=wrap;html=1;fillColor={fill};strokeColor={stroke};dashed=1;"
                  f"verticalAlign=top;align={g['talign']};spacingLeft=8;spacingRight=8;spacingTop=2;fontFamily=Times New Roman;"
                  f"fontSize={g['fs']};fontStyle=1;fontColor={INK};")
            cells.append(f'<mxCell id="{nid()}" value="{html.escape(_web(g["title"]))}" style="{st}" vertex="1" parent="1">'
                         f'<mxGeometry x="{g["x"]}" y="{g["y"]}" width="{g["w"]}" height="{g["h"]}" as="geometry"/></mxCell>')
        for key, n in self.nodes.items():
            fill, stroke = PAL[n["kind"]]
            lab = "<b>" + _web(n["lines"][0]) + "</b>"
            if len(n["lines"]) > 1:
                lab += "<br><font style=\"font-size:%dpx\">" % (n["fs"] - 1) + "<br>".join(
                    _web(s) for s in n["lines"][1:]) + "</font>"
            st = (f"rounded={1 if n['rounded'] else 0};arcSize=10;whiteSpace=wrap;html=1;fillColor={fill};"
                  f"strokeColor={stroke};strokeWidth=1.2;fontFamily=Times New Roman;fontSize={n['fs']};"
                  f"fontColor={INK};align={n['align']};spacing=4;" + ("dashed=1;" if n["dashed"] else ""))
            i = nid(); ids[key] = i
            cells.append(f'<mxCell id="{i}" value="{html.escape(lab)}" style="{st}" vertex="1" parent="1">'
                         f'<mxGeometry x="{n["x"]}" y="{n["y"]}" width="{n["w"]}" height="{n["h"]}" as="geometry"/></mxCell>')
        for t in self.texts:
            st = (f"text;html=1;align={t['align']};verticalAlign=middle;whiteSpace=wrap;fontFamily=Times New Roman;"
                  f"fontSize={t['fs']};fontColor={t['color']};" + ("fontStyle=2;" if t["italic"] else ""))
            cells.append(f'<mxCell id="{nid()}" value="{html.escape(_web(t["s"]))}" style="{st}" vertex="1" parent="1">'
                         f'<mxGeometry x="{t["x"]}" y="{t["y"]}" width="{t["w"]}" height="{t["h"]}" as="geometry"/></mxCell>')
        side = dict(right=(1, 0.5), left=(0, 0.5), top=(0.5, 0), bottom=(0.5, 1))
        for e in self.edges:
            ex, ey = side[e["sa"]]; nx_, ny_ = side[e["sb"]]
            st = (f"edgeStyle=orthogonalEdgeStyle;rounded=1;html=1;endArrow=blockThin;endFill=1;strokeWidth=1.2;"
                  f"strokeColor={e['color']};exitX={ex};exitY={ey};entryX={nx_};entryY={ny_};fontFamily=Times New Roman;"
                  f"fontSize=10;" + ("dashed=1;" if e["dashed"] else ""))
            pts = "".join(f'<mxPoint x="{x}" y="{y}"/>' for x, y in e["pts"])
            geo = f'<mxGeometry relative="1" as="geometry">' + (f'<Array as="points">{pts}</Array>' if pts else "") + "</mxGeometry>"
            cells.append(f'<mxCell id="{nid()}" value="{html.escape(e["label"] or "")}" style="{st}" edge="1" parent="1" '
                         f'source="{ids[e["a"]]}" target="{ids[e["b"]]}">{geo}</mxCell>')
        xml = (f'<mxfile host="app.diagrams.net"><diagram name="{self.name}" id="{self.name}">'
               f'<mxGraphModel dx="{self.W}" dy="{self.H}" grid="1" gridSize="10" guides="1" tooltips="1" connect="1" '
               f'arrows="1" fold="1" page="1" pageScale="1" pageWidth="{self.W}" pageHeight="{self.H}" math="0" shadow="0">'
               f'<root><mxCell id="0"/><mxCell id="1" parent="0"/>' + "".join(cells) + "</root></mxGraphModel></diagram></mxfile>")
        open(path, "w").write(xml)

    # ------------------------------------------------------------------ preview
    def to_png(self, path_noext, width_in):
        s = width_in / self.W                         # inches per px
        fig = plt.figure(figsize=(width_in, self.H * s))
        ax = fig.add_axes([0, 0, 1, 1])
        ax.set_xlim(0, self.W); ax.set_ylim(self.H, 0); ax.axis("off")
        pt = s * 72                                   # points per px
        for g in self.groups:
            fill, stroke = PAL[g["kind"]]
            ax.add_patch(FancyBboxPatch((g["x"], g["y"]), g["w"], g["h"], boxstyle="round,pad=0,rounding_size=6",
                                        fc=fill, ec=stroke, lw=0.8, ls=(0, (4, 2)), zorder=0))
            ax.text(g["x"] + 8 if g["talign"] == "left" else g["x"] + g["w"] - 8, g["y"] + 4, _mpl(g["title"]), ha=g["talign"], va="top", fontsize=g["fs"] * pt,
                    fontweight="bold", color=INK, zorder=1)
        for e in self.edges:
            a = self.port(e["a"], e["sa"]); b = self.port(e["b"], e["sb"])
            path = [a] + list(e["pts"])
            if not e["pts"]:
                if e["sa"] in ("right", "left") and e["sb"] in ("right", "left") and abs(a[1] - b[1]) > 1:
                    mx = (a[0] + b[0]) / 2; path += [(mx, a[1]), (mx, b[1])]
                elif e["sa"] in ("top", "bottom") and e["sb"] in ("top", "bottom") and abs(a[0] - b[0]) > 1:
                    my = (a[1] + b[1]) / 2; path += [(a[0], my), (b[0], my)]
                elif e["sa"] in ("top", "bottom") and e["sb"] in ("right", "left"):
                    path += [(a[0], b[1])]
                elif e["sa"] in ("right", "left") and e["sb"] in ("top", "bottom"):
                    path += [(b[0], a[1])]
            path.append(b)
            for p, q in zip(path[:-2], path[1:-1]):
                ax.plot([p[0], q[0]], [p[1], q[1]], color=e["color"], lw=1.2 * pt * 0.75,
                        ls=(0, (4, 2)) if e["dashed"] else "-", zorder=2, solid_capstyle="round")
            ax.add_patch(FancyArrowPatch(path[-2], path[-1], arrowstyle="-|>", mutation_scale=9 * pt * 0.9,
                                         color=e["color"], lw=1.2 * pt * 0.75, ls=(0, (4, 2)) if e["dashed"] else "-",
                                         shrinkA=0, shrinkB=0.5, zorder=2))
            if e["label"]:
                p, q = path[len(path) // 2 - 1], path[len(path) // 2]
                ax.text((p[0] + q[0]) / 2, (p[1] + q[1]) / 2 - 3, e["label"], ha="center", va="bottom",
                        fontsize=9 * pt, color="#52514e", style="italic", zorder=4,
                        bbox=dict(fc="white", ec="none", pad=0.3, alpha=0.9))
        for n in self.nodes.values():
            fill, stroke = PAL[n["kind"]]
            ax.add_patch(FancyBboxPatch((n["x"], n["y"]), n["w"], n["h"],
                                        boxstyle=f"round,pad=0,rounding_size={6 if n['rounded'] else 0.01}",
                                        fc=fill, ec=stroke, lw=0.9, ls=(0, (3, 2)) if n["dashed"] else "-", zorder=3))
            fs = n["fs"] * pt
            nl = len(n["lines"])
            lh = n["fs"] * 1.22
            tot = lh + (nl - 1) * (n["fs"] - 1) * 1.22
            y = n["y"] + n["h"] / 2 - tot / 2 + lh / 2
            xc = n["x"] + n["w"] / 2 if n["align"] == "center" else n["x"] + 6
            ha = "center" if n["align"] == "center" else "left"
            ax.text(xc, y, _mpl(n["lines"][0]), ha=ha, va="center", fontsize=fs, fontweight="bold", color=INK, zorder=4)
            y += lh / 2 + (n["fs"] - 1) * 1.22 / 2
            for l in n["lines"][1:]:
                ax.text(xc, y, _mpl(l), ha=ha, va="center", fontsize=(n["fs"] - 1) * pt, color=INK, zorder=4)
                y += (n["fs"] - 1) * 1.22
        for t in self.texts:
            xc = t["x"] + t["w"] / 2 if t["align"] == "center" else t["x"]
            ax.text(xc, t["y"] + t["h"] / 2, _mpl(t["s"]), ha=t["align"] if t["align"] != "center" else "center",
                    va="center", fontsize=t["fs"] * pt, color=t["color"], style="italic" if t["italic"] else "normal",
                    zorder=4)
        for ext in ("png", "pdf"):
            fig.savefig(f"{path_noext}.{ext}", dpi=600)
        plt.close(fig)
