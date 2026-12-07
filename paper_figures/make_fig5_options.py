"""OAC-vs-CE paired-difference figure in three layouts (two-column page, one column wide).
The paper uses optionC_heat_table.png as fig_oac_delta.png.

Usage: python make_fig5_options.py [outdir] [results_dir]
"""
import json, os, collections, sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.lines import Line2D
from matplotlib.colors import LinearSegmentedColormap, TwoSlopeNorm

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "out")
os.makedirs(OUT, exist_ok=True)
for f in fm.findSystemFonts():
    if "texgyretermes" in f.lower():
        fm.fontManager.addfont(f)
FS = 8.0
plt.rcParams.update({
    "font.family": ["TeX Gyre Termes", "STIXGeneral"], "mathtext.fontset": "stix", "font.size": FS,
    "axes.titlesize": FS + 0.5, "axes.labelsize": FS, "legend.fontsize": FS - 0.5,
    "xtick.labelsize": FS - 0.5, "ytick.labelsize": FS - 0.5,
    "axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": "#52514e", "axes.linewidth": 0.6,
    "xtick.color": "#52514e", "ytick.color": "#52514e", "xtick.major.width": 0.6, "ytick.major.width": 0.6,
    "grid.color": "#e4e3df", "grid.linewidth": 0.5, "legend.frameon": False,
    "savefig.dpi": 600, "savefig.bbox": "tight", "savefig.pad_inches": 0.02})
INK, INK2 = "#0b0b0b", "#52514e"
BLUE, ORANGE = "#2a78d6", "#eb6834"

RES = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, "..", "results")
R = [json.loads(l) for l in open(os.path.join(RES, "runs.jsonl"))]
def acc(r, c="original"): return r["conditions"][c]["clip_acc"]
def osi(r, c): return (acc(r) - acc(r, c)) / acc(r)
def splice(r):
    c = r["conditions"]; p0 = c["original"]["p_true"]
    return (p0 - c["splice_other"]["p_true"]) - (p0 - c["splice_same"]["p_true"])
METRICS = [("Clip accuracy", acc), ("Recording accuracy", lambda r: r["conditions"]["original"]["rec_acc"]),
           ("Hard-pair silhouette", lambda r: r["conditions"]["original"]["silhouette_hard"]),
           ("Splice effect", splice), ("OSI, reverse", lambda r: osi(r, "reverse")),
           ("OSI, shuffle 2 s$^{\\dagger}$", lambda r: osi(r, "shuffle_2s")),
           ("OSI, shuffle 5 s", lambda r: osi(r, "shuffle_5s"))]
SET = [("carnatic", "cnnlstm"), ("carnatic", "transformer"), ("hindustani", "cnnlstm"), ("hindustani", "transformer")]
D = {}
for t, m in SET:
    pick = lambda v: {(r["seed"], r["fold"]): r for r in R if r["group"] == "deep_main" and r["tradition"] == t
                      and r["model"] == m and r["variant"] == v}
    ce, oa = pick("ce"), pick("oac"); k = sorted(set(ce) & set(oa))
    for lab, f in METRICS:
        d = np.array([f(oa[i]) - f(ce[i]) for i in k])
        D[(t, m, lab)] = (d.mean(), 1.96 * d.std(ddof=1) / np.sqrt(len(d)))
labels = [m[0] for m in METRICS]

def save(fig, name):
    fig.savefig(os.path.join(OUT, name + ".png")); plt.close(fig)

# ------------------------------------------------ Option A: two small-multiple panels (Carnatic | Hindustani)
fig, axes = plt.subplots(1, 2, figsize=(3.5, 2.55), sharey=True, sharex=True)
for ax, t in zip(axes, ["carnatic", "hindustani"]):
    for mi, lab in enumerate(labels):
        if mi % 2 == 0:
            ax.axhspan(mi - 0.5, mi + 0.5, color="#f6f5f1", lw=0, zorder=0)
        for off, m, col, mk in ((-0.16, "cnnlstm", BLUE, "o"), (0.16, "transformer", ORANGE, "s")):
            mu, ci = D[(t, m, lab)]
            ax.errorbar(mu, mi + off, xerr=ci, color=col, marker=mk, ms=3.6, mec="white", mew=0.5,
                        lw=0.9, capsize=1.4, zorder=3)
    ax.axvline(0, color=INK2, lw=0.6, zorder=1)
    ax.set_title(t.capitalize(), pad=3)
    ax.set_xlim(-0.13, 0.16); ax.set_xticks([-0.1, 0, 0.1]); ax.set_xticklabels(["$-$0.1", "0", "+0.1"])
    ax.grid(axis="x", visible=True); ax.grid(axis="y", visible=False)
    ax.tick_params(axis="y", length=0)
axes[0].set_yticks(range(len(labels))); axes[0].set_yticklabels(labels); axes[0].set_ylim(len(labels) - 0.5, -0.5)
fig.supxlabel(r"Paired difference, OAC $-$ CE (mean, 95% CI)", fontsize=FS, y=0.02)
fig.legend(handles=[Line2D([], [], color=BLUE, marker="o", ls="-", lw=0.9, ms=3.6, label="CNN-LSTM"),
                    Line2D([], [], color=ORANGE, marker="s", ls="-", lw=0.9, ms=3.6, label="Transformer")],
           loc="lower center", bbox_to_anchor=(0.6, 0.97), ncol=2, columnspacing=1.2)
fig.tight_layout(w_pad=0.6)
save(fig, "optionA_two_panels")

# ------------------------------------------------ Option B: single panel, grouped rows with section labels
groups = [("Recognition", [0, 1, 2, 3]), ("Order sensitivity", [4, 5, 6])]
fig, ax = plt.subplots(figsize=(3.5, 3.0))
ticks, tlabs, heads, rows, y = [], [], [], [], 0.0
for gname, idx in groups:
    ticks.append(y); tlabs.append(gname); heads.append(len(ticks) - 1); y += 0.75
    for i in idx:
        lab = labels[i]
        for off, (t, m), col, mk in zip([-0.27, -0.09, 0.09, 0.27], SET, [BLUE, ORANGE, BLUE, ORANGE],
                                        ["o", "s", "o", "s"]):
            mu, ci = D[(t, m, lab)]
            ax.errorbar(mu, y + off, xerr=ci, color=col, marker=mk, ms=3.4, lw=0.8, capsize=1.2,
                        mfc=col if t == "carnatic" else "white", mec=col, mew=0.8, zorder=3)
        ticks.append(y); tlabs.append(lab); rows.append(y); y += 1.0
    y += 0.1
for yy in rows[::2]:
    ax.axhspan(yy - 0.45, yy + 0.45, color="#f6f5f1", lw=0, zorder=0)
ax.axvline(0, color=INK2, lw=0.6, zorder=1)
ax.set_yticks(ticks); ax.set_yticklabels(tlabs); ax.set_ylim(y - 0.55, -0.45); ax.tick_params(axis="y", length=0)
for k in heads:
    tl = ax.get_yticklabels()[k]; tl.set_fontweight("bold"); tl.set_color(INK)
ax.grid(axis="x", visible=True); ax.grid(axis="y", visible=False)
ax.set_xlim(-0.13, 0.16)
ax.set_xlabel(r"Paired difference, OAC $-$ CE (mean, 95% CI)")
ax.text(-0.004, -0.02, r"$\leftarrow$ lower with OAC", ha="right", va="center", fontsize=FS - 1.3, color=INK2,
        style="italic", transform=ax.get_xaxis_transform() if False else ax.transData)
ax.text(0.004, -0.02, r"higher with OAC $\rightarrow$", ha="left", va="center", fontsize=FS - 1.3, color=INK2,
        style="italic")
h = [Line2D([], [], color=BLUE, marker="o", ls="", ms=3.4, label="CNN-LSTM"),
     Line2D([], [], color=ORANGE, marker="s", ls="", ms=3.4, label="Transformer"),
     Line2D([], [], color=INK2, marker="o", ls="", ms=3.4, label="Carnatic"),
     Line2D([], [], color=INK2, marker="o", ls="", ms=3.4, mfc="white", label="Hindustani")]
ax.legend(handles=h, loc="lower center", bbox_to_anchor=(0.4, 1.0), ncol=4, handletextpad=0.2, columnspacing=0.8)
fig.tight_layout()
save(fig, "optionB_grouped")

# ------------------------------------------------ Option C: annotated diverging heat-table
cmap = LinearSegmentedColormap.from_list("pastel_div", ["#e98a6a", "#f6d7c9", "#f4f3ef", "#cfe0f5", "#5f9be0"])
M = np.array([[D[(t, m, lab)][0] for (t, m) in SET] for lab in labels])
S = np.array([[abs(D[(t, m, lab)][0]) > D[(t, m, lab)][1] for (t, m) in SET] for lab in labels])
fig, ax = plt.subplots(figsize=(3.5, 2.45))
ax.imshow(M, cmap=cmap, norm=TwoSlopeNorm(0, -0.12, 0.12), aspect="auto")
for i in range(M.shape[0]):
    for j in range(M.shape[1]):
        v = M[i, j]
        v = 0.0 if abs(v) < 5e-4 else v
        ax.text(j, i, (".000" if v == 0 else f"{v:+.3f}").replace("+0.", "+.").replace("-0.", "−."), ha="center", va="center",
                fontsize=FS - 0.5, color=INK, fontweight="bold" if S[i, j] else "normal")
ax.set_xticks(range(4)); ax.set_xticklabels(["CNN-LSTM", "Transformer", "CNN-LSTM", "Transformer"])
ax.xaxis.tick_top(); ax.tick_params(axis="both", length=0)
ax.set_yticks(range(len(labels))); ax.set_yticklabels(labels)
for s in ax.spines.values(): s.set_visible(False)
ax.set_xticks(np.arange(-0.5, 4, 1), minor=True); ax.set_yticks(np.arange(-0.5, len(labels), 1), minor=True)
ax.grid(which="minor", color="white", lw=1.6); ax.grid(which="major", visible=False)
ax.tick_params(which="minor", length=0)
ax.axvline(1.5, color="white", lw=4)
ax.text(0.5, -1.25, "Carnatic", ha="center", va="bottom", fontsize=FS, fontweight="bold")
ax.text(2.5, -1.25, "Hindustani", ha="center", va="bottom", fontsize=FS, fontweight="bold")
ax.set_xlabel(r"OAC $-$ CE, mean paired difference (bold: 95% CI excludes 0)", fontsize=FS - 0.5, labelpad=4)
fig.tight_layout()
save(fig, "optionC_heat_table")
print("ok")
