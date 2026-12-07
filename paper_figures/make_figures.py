"""Generate all data figures of the paper (two-column or single-column page layout).

Usage:  python make_figures.py <layout> <outdir> [results_dir] [cache_dir]
        layout in {twocol, onecol}; results_dir defaults to ../results, cache_dir to ../cache
Reads results_dir/runs.jsonl and cache_dir/carnatic_frame50ms.npz (written by the notebook);
writes 600-dpi PNGs and vector PDFs.
"""
import json, sys, os, collections
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.lines import Line2D
from matplotlib.patches import Patch

VENUE, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__))
RES = sys.argv[3] if len(sys.argv) > 3 else os.path.join(HERE, "..", "results")
RUNS = os.path.join(RES, "runs.jsonl")
CACHE = sys.argv[4] if len(sys.argv) > 4 else os.path.join(HERE, "..", "cache")

for f in fm.findSystemFonts():
    if "texgyretermes" in f.lower():
        fm.fontManager.addfont(f)

SPEC = dict(twocol=dict(col=3.5, full=7.16, fs=8.0), onecol=dict(col=4.8, full=4.8, fs=8.5))[VENUE]
FS = SPEC["fs"]
plt.rcParams.update({
    "font.family": "TeX Gyre Termes", "mathtext.fontset": "stix",
    "font.size": FS, "axes.titlesize": FS + 0.5, "axes.labelsize": FS, "legend.fontsize": FS - 0.5,
    "xtick.labelsize": FS - 0.5, "ytick.labelsize": FS - 0.5,
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.edgecolor": "#52514e", "axes.linewidth": 0.6, "xtick.color": "#52514e", "ytick.color": "#52514e",
    "xtick.major.width": 0.6, "ytick.major.width": 0.6, "axes.labelcolor": "#0b0b0b",
    "grid.color": "#e4e3df", "grid.linewidth": 0.5, "axes.grid": True, "axes.axisbelow": True,
    "legend.frameon": False, "savefig.dpi": 600, "savefig.bbox": "tight", "savefig.pad_inches": 0.02,
})

# validated categorical order (blue, orange, aqua, yellow, magenta, green, violet)
C = dict(cnnlstm="#2a78d6", transformer="#eb6834", tdms_knn="#1baf7a", pcdd_svm="#eda100", pcd_svm="#e87ba4")
NAME = dict(cnnlstm="CNN-LSTM", transformer="Transformer", tdms_knn="TDMS+kNN", pcdd_svm="PCDD+SVM", pcd_svm="PCD+SVM")
INK, INK2 = "#0b0b0b", "#52514e"


def tint(hex_, a):
    """Mix a colour with white (a = share of the colour)."""
    h = hex_.lstrip("#")
    rgb = np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)]) / 255
    return tuple(1 - a * (1 - rgb))


def save(fig, name):
    for ext in ("png", "pdf"):
        fig.savefig(os.path.join(OUT, f"{name}.{ext}"))
    plt.close(fig)


R = [json.loads(l) for l in open(RUNS)]
G = collections.defaultdict(list)
for r in R:
    G[(r["group"], r["tradition"], r["protocol"], r["model"], r["variant"], r["clip_s"])].append(r)


def acc(r, c="original"):
    return r["conditions"][c]["clip_acc"]


def osi(r, c):
    return (acc(r) - acc(r, c)) / acc(r)


def runs(trad, model, variant="ce", group=None, protocol="recording", clip=30.0):
    if model in ("pcd_svm", "pcdd_svm", "tdms_knn"):
        variant = "-"
        group = group or "baselines"
    group = group or "deep_main"
    return G[(group, trad, protocol, model, variant, clip)]


TRADS = ["carnatic", "hindustani"]
SEGS = [0.5, 2.0, 5.0, 10.0]
stats = {}

# ---------------------------------------------------------------- Fig: order sensitivity vs segment length
fig, axes = plt.subplots(1, 2, figsize=(SPEC["full"] if VENUE == "twocol" else SPEC["col"], 1.85 if VENUE == "twocol" else 2.15),
                         sharey=True)
models = ["cnnlstm", "transformer", "tdms_knn", "pcdd_svm", "pcd_svm"]
for ax, trad in zip(axes, TRADS):
    for m in models:
        rs = runs(trad, m)
        sh = np.array([[osi(r, f"shuffle_{s:g}s") for s in SEGS] for r in rs])
        ct = np.array([[osi(r, f"cut_{s:g}s") for s in SEGS] for r in rs])
        stats[(trad, m, "shuffle")] = sh.mean(0).round(3).tolist()
        ax.errorbar(SEGS, sh.mean(0), yerr=sh.std(0, ddof=1), color=C[m], lw=1.4, marker="o", ms=3.6,
                    mec="white", mew=0.6, capsize=1.6, elinewidth=0.7, zorder=3)
        if m in ("cnnlstm", "transformer"):
            ax.plot(SEGS, ct.mean(0), color=C[m], lw=1.0, ls=(0, (3, 2)), marker="o", ms=3.2, mfc="white",
                    mec=C[m], mew=0.8, zorder=2)
    ax.set_xscale("log")
    ax.set_xticks(SEGS)
    ax.set_xticklabels(["0.5", "2", "5", "10"])
    ax.minorticks_off()
    ax.set_xlabel("Segment length (s)")
    ax.set_title(trad.capitalize(), pad=3)
    ax.set_ylim(-0.03, 0.70)
    ax.grid(axis="x", visible=False)
axes[0].set_ylabel("Order-sensitivity index")
h = [Line2D([], [], color=C[m], lw=1.4, marker="o", ms=3.6, mec="white", label=NAME[m]) for m in models]
h += [Line2D([], [], color=INK2, lw=1.4, label="shuffle"),
      Line2D([], [], color=INK2, lw=1.0, ls=(0, (3, 2)), marker="o", ms=3.2, mfc="white", label="cut only")]
ncol = 7 if VENUE == "twocol" else 4
fig.legend(handles=h, loc="lower center", bbox_to_anchor=(0.5, 0.99), ncol=ncol, handlelength=1.8,
           columnspacing=1.0, handletextpad=0.4)
fig.tight_layout(w_pad=1.2)
save(fig, "fig_osi")

# ---------------------------------------------------------------- Fig: leakage across split protocols
prot = [("random_clip", "leakage_random", "Random clip"), ("recording", "deep_main", "Recording-disjoint"),
        ("artist", "leakage_artist", "Artist-disjoint")]
groups = [("carnatic", "cnnlstm"), ("carnatic", "pcd_svm"), ("hindustani", "cnnlstm"), ("hindustani", "pcd_svm")]
pcol = [tint("#2a78d6", 0.28), tint("#2a78d6", 0.55), tint("#2a78d6", 0.9)]
fig, ax = plt.subplots(figsize=(SPEC["col"], 1.9 if VENUE == "twocol" else 2.1))
w = 0.26
for gi, (trad, m) in enumerate(groups):
    for pi, (p, grp, lab) in enumerate(prot):
        if p == "recording":
            rs = runs(trad, m) if m == "cnnlstm" else runs(trad, m)
        else:
            rs = G[(grp, trad, p, m, "ce" if m == "cnnlstm" else "-", 30.0)]
        x = gi + (pi - 1) * w
        if not rs:
            ax.text(x, 0.03, "n/a", ha="center", va="bottom", fontsize=FS - 1.5, color=INK2, rotation=90)
            continue
        v = np.array([acc(r) for r in rs])
        stats[("leak", trad, m, p)] = (round(v.mean(), 3), round(v.std(ddof=1), 3), len(v))
        ax.bar(x, v.mean(), w - 0.03, color=pcol[pi], edgecolor=tint("#2a78d6", 1.0), linewidth=0.5, zorder=2)
        ax.errorbar(x, v.mean(), yerr=v.std(ddof=1), color=INK2, lw=0.7, capsize=1.4, zorder=3)
        ax.text(x, v.mean() + v.std(ddof=1) + 0.015, f"{v.mean():.2f}", ha="center", va="bottom",
                fontsize=FS - 2.2, color=INK)
ax.set_xticks(range(4))
ax.set_xticklabels(["CNN-LSTM\nCarnatic", "PCD+SVM\nCarnatic", "CNN-LSTM\nHindustani", "PCD+SVM\nHindustani"])
ax.set_ylabel("Clip accuracy")
ax.set_ylim(0, 1.08)
ax.grid(axis="x", visible=False)
ax.axvline(1.5, color="#c9c8c3", lw=0.6, zorder=1)
ax.legend(handles=[Patch(fc=pcol[i], ec=tint("#2a78d6", 1.0), lw=0.5, label=prot[i][2]) for i in range(3)],
          loc="lower center", bbox_to_anchor=(0.5, 1.0), ncol=3, handlelength=1.2, columnspacing=1.0)
fig.tight_layout()
save(fig, "fig_leakage")

# ---------------------------------------------------------------- Fig: paired OAC - CE deltas
def splice_eff(r):
    c = r["conditions"]
    p0 = c["original"]["p_true"]
    return (p0 - c["splice_other"]["p_true"]) - (p0 - c["splice_same"]["p_true"])


metrics = [("Clip accuracy", lambda r: acc(r)),
           ("Recording accuracy", lambda r: r["conditions"]["original"]["rec_acc"]),
           ("Hard-pair silhouette", lambda r: r["conditions"]["original"]["silhouette_hard"]),
           ("Splice effect", splice_eff),
           ("OSI, reverse", lambda r: osi(r, "reverse")),
           ("OSI, shuffle 2 s$^{\\dagger}$", lambda r: osi(r, "shuffle_2s")),
           ("OSI, shuffle 5 s", lambda r: osi(r, "shuffle_5s"))]
settings = [("carnatic", "cnnlstm", "#2a78d6", "o"), ("carnatic", "transformer", "#eb6834", "s"),
            ("hindustani", "cnnlstm", "#2a78d6", "o"), ("hindustani", "transformer", "#eb6834", "s")]
fig, ax = plt.subplots(figsize=(SPEC["col"], 2.55 if VENUE == "twocol" else 2.8))
off = np.array([-0.27, -0.09, 0.09, 0.27])
for si, (trad, m, col, mk) in enumerate(settings):
    ce = {(r["seed"], r["fold"]): r for r in runs(trad, m, "ce")}
    oa = {(r["seed"], r["fold"]): r for r in runs(trad, m, "oac")}
    keys = sorted(set(ce) & set(oa))
    for mi, (lab, f) in enumerate(metrics):
        d = np.array([f(oa[k]) - f(ce[k]) for k in keys])
        stats[("delta", trad, m, lab)] = (round(d.mean(), 4), round(d.std(ddof=1), 4), len(d))
        y = mi + off[si]
        hollow = trad == "hindustani"
        ax.errorbar(d.mean(), y, xerr=1.96 * d.std(ddof=1) / np.sqrt(len(d)), color=col, lw=0.9, capsize=1.3,
                    marker=mk, ms=3.8, mfc="white" if hollow else col, mec=col, mew=0.9, zorder=3)
ax.axvline(0, color=INK2, lw=0.7, zorder=1)
for mi in range(len(metrics)):
    if mi % 2 == 0:
        ax.axhspan(mi - 0.5, mi + 0.5, color="#f4f3ef", zorder=0, lw=0)
ax.set_yticks(range(len(metrics)))
ax.set_yticklabels([m[0] for m in metrics])
ax.set_ylim(len(metrics) - 0.5, -0.5)
ax.grid(axis="y", visible=False)
ax.set_xlabel(r"Paired difference, OAC $-$ CE (mean, 95% CI)")
h = [Line2D([], [], color="#2a78d6", marker="o", ls="", ms=3.8, label="CNN-LSTM"),
     Line2D([], [], color="#eb6834", marker="s", ls="", ms=3.8, label="Transformer"),
     Line2D([], [], color=INK2, marker="o", ls="", ms=3.8, label="Carnatic (filled)"),
     Line2D([], [], color=INK2, marker="o", ls="", ms=3.8, mfc="white", label="Hindustani (hollow)")]
ax.legend(handles=h, loc="lower center", bbox_to_anchor=(0.42, 1.0), ncol=2, handletextpad=0.3, columnspacing=1.0)
fig.tight_layout()
save(fig, "fig_oac_delta")

# ---------------------------------------------------------------- Fig: clip length
fig, ax = plt.subplots(figsize=(SPEC["col"], 1.7 if VENUE == "twocol" else 2.0))
L = [15.0, 30.0, 60.0, 120.0]
for trad, ls in (("carnatic", "-"), ("hindustani", (0, (3, 2)))):
    for v, col in (("ce", "#2a78d6"), ("oac", "#eb6834")):
        xs, ms, sd = [], [], []
        for l in L:
            rs = G[("clip_length", trad, "recording", "cnnlstm", v, l)] if l != 30.0 else runs(trad, "cnnlstm", v)
            if rs:
                a = np.array([acc(r) for r in rs])
                xs.append(l); ms.append(a.mean()); sd.append(a.std(ddof=1))
                stats[("clip", trad, v, l)] = (round(a.mean(), 3), round(a.std(ddof=1), 3), len(a))
        ax.errorbar(xs, ms, yerr=sd, color=col, ls=ls, lw=1.3, marker="o", ms=3.5,
                    mfc="white" if trad == "hindustani" else col, mec=col, capsize=1.5, elinewidth=0.7)
ax.set_xscale("log"); ax.set_xticks(L); ax.set_xticklabels(["15", "30", "60", "120"]); ax.minorticks_off()
ax.set_xlabel("Clip length (s)"); ax.set_ylabel("Clip accuracy")
ax.grid(axis="x", visible=False)
h = [Line2D([], [], color="#2a78d6", lw=1.3, label="CE"), Line2D([], [], color="#eb6834", lw=1.3, label="OAC"),
     Line2D([], [], color=INK2, lw=1.3, marker="o", ms=3.5, label="Carnatic"),
     Line2D([], [], color=INK2, lw=1.3, ls=(0, (3, 2)), marker="o", mfc="white", ms=3.5, label="Hindustani")]
ax.legend(handles=h, loc="lower right", ncol=2, handlelength=1.8, columnspacing=0.8)
fig.tight_layout()
save(fig, "fig_cliplen")

# ---------------------------------------------------------------- Fig: perturbation illustration (real contour)
if not os.path.exists(os.path.join(CACHE, "carnatic_frame50ms.npz")):
    print("cache not found; skipping fig_perturb (run the notebook first)")
    json.dump({str(k): v for k, v in stats.items()}, open(os.path.join(OUT, "figure_stats.json"), "w"), indent=0)
    sys.exit(0)
z = np.load(os.path.join(CACHE, "carnatic_frame50ms.npz"), allow_pickle=True)
cents, offs = z["cents"], z["offsets"]
recs = json.loads(str(z["recs_json"]))
def clip_of(i, start_s, dur=30.0):
    s = offs[i] + int(start_s / 0.05)
    return cents[s:s + int(dur / 0.05)].astype(float)
ia = next(i for i, r in enumerate(recs) if r["raga"] == "Harikāmbhōji")
ib = next(i for i, r in enumerate(recs) if r["raga"] == "Kāṁbhōji")
x = clip_of(ia, 120.0)
donor = clip_of(ib, 120.0)
seg = 40                                    # 2 s at 50 ms
nseg = len(x) // seg
rng = np.random.default_rng(3)
perm = rng.permutation(nseg)
gap = 2
rows = [("Original", [(k, x[k * seg:(k + 1) * seg], k) for k in range(nseg)]),
        ("Cut only (2 s)", [(k, x[k * seg + (gap if k else 0):(k + 1) * seg], k) for k in range(nseg)]),
        ("Shuffle (2 s)", [(j, x[k * seg + (gap if k else 0):(k + 1) * seg], k) for j, k in enumerate(perm)]),
        ("Reverse", [(nseg - 1 - k, x[k * seg:(k + 1) * seg][::-1], k) for k in range(nseg)])]
sp_idx = set(np.random.default_rng(5).choice(nseg, nseg // 2, replace=False).tolist())
rows.append(("Splice (allied rāga)", [(k, donor[k * seg:(k + 1) * seg] if k in sp_idx else x[k * seg:(k + 1) * seg],
                                        -1 if k in sp_idx else k) for k in range(nseg)]))
cmap = plt.get_cmap("Blues")
fig, axes = plt.subplots(len(rows), 1, figsize=(SPEC["col"], 3.3 if VENUE == "twocol" else 3.7), sharex=True)
lo, hi = np.percentile(np.r_[x, donor], [1, 99])
for ax, (lab, parts) in zip(axes, rows):
    for pos, y, src in parts:
        t0 = pos * 2.0
        fc = tint("#eb6834", 0.35) if src == -1 else cmap(0.12 + 0.55 * src / (nseg - 1))
        ax.axvspan(t0, t0 + 2.0, color=fc, lw=0, zorder=0)
        tt = t0 + np.arange(len(y)) * 2.0 / seg
        ax.plot(tt, y, color=INK, lw=0.55, zorder=2)
        ax.axvline(t0, color="white", lw=0.8, zorder=1)
    ax.set_ylim(lo - 50, hi + 50)
    ax.set_yticks([0, 700, 1200]) if hi > 1200 else ax.set_yticks([0, 700])
    ax.grid(False)
    ax.text(0.005, 0.96, lab, transform=ax.transAxes, ha="left", va="top", fontsize=FS - 1, color=INK,
            bbox=dict(fc="white", ec="none", alpha=0.85, pad=0.8))
    ax.spines["bottom"].set_visible(ax is axes[-1])
    ax.tick_params(axis="x", length=0 if ax is not axes[-1] else 2.5)
axes[-1].set_xlim(0, 30)
axes[-1].set_xlabel("Time (s)")
fig.supylabel("Pitch (cents re. tonic)", fontsize=FS, x=0.0)
fig.tight_layout(h_pad=0.25)
save(fig, "fig_perturb")

json.dump({str(k): v for k, v in stats.items()}, open(os.path.join(OUT, "figure_stats.json"), "w"), indent=0)
print("done", VENUE)
