"""Framework-overview and OAC-training diagrams, three layout options each.

Usage: python make_diagrams.py <outdir>
Writes <name>.drawio (open in diagrams.net) plus <name>.png/.pdf previews.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from diagram_engine import Diagram

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)

# ============================================================== Framework overview
# ---------- Option A: four columns, left to right (full text width)
d = Diagram("framework_optionA", 720, 236)
cols = [("① Data and protocol", "data"), ("② Models", "model"), ("③ Test-time perturbations", "pert"),
        ("④ Measures", "metric")]
CW, GAP, X0 = 165, 20, 5
content = {
    "data": [("CompMusic RRD features", "Carnatic 480 rec. / 40 rāgas", "Hindustani 300 rec. / 30 rāgas"),
             ("Pre-processing", "tonic-normalised cents", "50 ms frames, 30 s clips"),
             ("Split protocols", "random-clip · recording-", "disjoint · artist-disjoint")],
    "model": [("Classical baselines", "PCD+SVM · PCDD+SVM", "TDMS-style surface + kNN"),
              ("Deep encoders", "CNN-LSTM · Transformer", "attention / mean pooling"),
              ("Training objective", "CE  or  CE + λ·OAC", "(order-aware contrastive)")],
    "pert": [("Order vs. cut control", "shuffle s ∈ {0.5, 2, 5, 10} s", "cut-only at the same s"),
             ("Local direction", "time reversal", "within-segment block shuffle"),
             ("Content substitution", "splice: allied rāga", "splice: same rāga (control)")],
    "metric": [("Accuracy", "clip · recording · macro-F1", "hard-pair pairwise accuracy"),
               ("Order sensitivity", "OSI · excess over cut", "splice effect · silhouette"),
               ("Statistics", "5 folds × 3 seeds", "corrected t · Wilcoxon · McNemar")],
}
for ci, (title, kind) in enumerate(cols):
    gx = X0 + ci * (CW + GAP)
    d.group(gx, 4, CW, 228, title, fs=11)
    for ri, lines in enumerate(content[kind]):
        d.node(f"{kind}{ri}", gx + 8, 28 + ri * 68, CW - 16, 58, list(lines), kind=kind, fs=10.5)
        if ri:
            d.edge(f"{kind}{ri-1}", f"{kind}{ri}", "bottom", "top")
d.edge("data1", "model1", label="train")
d.edge("model1", "pert1", label="held-out clips")
d.edge("pert1", "metric1", label="predictions")
FRAME_A = d

# ---------- Option B: four bands stacked vertically (single column)
d = Diagram("framework_optionB", 360, 470)
bands = [("① Data and protocol", "data", [("CompMusic RRD", "480 + 300 rec."), ("Pre-process", "cents, 50 ms, 30 s"),
                                         ("Splits", "clip / rec. / artist")]),
         ("② Models", "model", [("Classical", "PCD · PCDD · TDMS"), ("Deep", "CNN-LSTM · Transf."),
                               ("Objective", "CE or CE+λ·OAC")]),
         ("③ Test-time perturbations", "pert", [("Shuffle vs cut", "s = 0.5 – 10 s"), ("Direction", "reverse · within-seg."),
                                               ("Splice", "allied / same rāga")]),
         ("④ Measures", "metric", [("Accuracy", "clip · rec. · pairs"), ("Sensitivity", "OSI · excess · splice"),
                                  ("Statistics", "Wilcoxon · McNemar")])]
for bi, (title, kind, items) in enumerate(bands):
    gy = 4 + bi * 117
    d.group(4, gy, 352, 100, title, fs=11)
    for ii, lines in enumerate(items):
        d.node(f"{kind}{ii}", 12 + ii * 115, gy + 26, 106, 64, list(lines), kind=kind, fs=10.5)
        if ii:
            d.edge(f"{kind}{ii-1}", f"{kind}{ii}")
    if bi:
        prev = bands[bi - 1][1]
        d.edge(f"{prev}1", f"{kind}1", "bottom", "top")
FRAME_B = d

# ---------- Option C: training lane over testing lane (full text width)
d = Diagram("framework_optionC", 720, 214)
d.group(4, 4, 712, 96, "Training (train folds only)", fs=11)
d.group(4, 112, 712, 98, "Evaluation (held-out data)", fs=11, talign="right")
d.node("data", 14, 30, 150, 60, ["CompMusic RRD features", "Carnatic 40 rāgas, Hindustani 30", "pitch + tonic only"], "data", 10.5)
d.node("prep", 190, 30, 150, 60, ["Pre-processing", "tonic-normalised cents", "50 ms frames, 30 s clips"], "data", 10.5)
d.node("split", 366, 30, 150, 60, ["Split protocol", "random-clip · recording-", "disjoint · artist-disjoint"], "data", 10.5)
d.node("model", 542, 30, 164, 60, ["Models", "PCD · PCDD · TDMS baselines", "CNN-LSTM / Transformer, CE | OAC"], "model", 10.5)
d.node("test", 14, 138, 150, 62, ["Held-out clips", "same pre-processing", "paired across models"], "data", 10.5)
d.node("pert", 190, 138, 194, 62, ["Perturbation battery", "shuffle · cut-only · reverse", "within-segment · splice (allied/same)"], "pert", 10.5)
d.node("pred", 410, 138, 120, 62, ["Frozen model", "posterior p(rāga | clip)"], "model", 10.5)
d.node("meas", 556, 138, 150, 62, ["Measures", "accuracy · OSI · excess over cut", "splice effect · paired tests"], "metric", 10.5)
d.edge("data", "prep"); d.edge("prep", "split"); d.edge("split", "model")
d.edge("split", "test", "bottom", "top", pts=[(441, 106), (89, 106)])
d.edge("test", "pert"); d.edge("pert", "pred"); d.edge("pred", "meas")
d.edge("model", "pred", "bottom", "top", pts=[(624, 106), (470, 106)], dashed=True, label="trained weights")
FRAME_C = d

# ============================================================== OAC training
# ---------- Option A: inputs left, encoder centre, heads right (single column)
d = Diagram("oac_optionA", 388, 262)
inp = [("Anchor clip", "rāga r, uniform cuts", "data"),
       ("Positive", "rāga r, other rec./artist", "data"),
       ("Same-scale negative", "allied rāga  (weight α)", "loss"),
       ("Order negative", "anchor, segments reordered (β)", "loss")]
for i, (t, s, k) in enumerate(inp):
    d.node(f"in{i}", 4, 6 + i * 50, 128, 42, [t, s], k, 9.5)
    d.edge(f"in{i}", "enc")
d.node("enc", 160, 50, 74, 112, ["Shared", "encoder f", "CNN-LSTM /", "Transformer"], "model", 9.5)
d.node("cls", 262, 22, 112, 50, ["Classifier head", "→ ℒ_CE", "(label smoothing 0.1)"], "metric", 9.5)
d.node("proj", 262, 140, 112, 50, ["Projection head g", "→ ℒ_OAC (τ = 0.1)", "weighted SupCon"], "metric", 9.5)
d.edge("enc", "cls"); d.edge("enc", "proj")
d.node("tot", 160, 214, 214, 40, ["ℒ = ℒ_CE + λ · ℒ_OAC", "λ = 1,  α = β = 2"], "neutral", 10)
d.edge("cls", "tot", "right", "right", pts=[(383, 47), (383, 234)])
d.edge("proj", "tot", "bottom", "top", pts=[(318, 206), (267, 206)])
OAC_A = d

# ---------- Option B: inputs on top, flowing downwards (single column)
d = Diagram("oac_optionB", 380, 300)
for i, (t, s, k) in enumerate([("Anchor", "rāga r, cut", "data"), ("Positive", "rāga r, other rec.", "data"),
                                ("Same-scale neg.", "allied rāga, ×α", "loss"), ("Order neg.", "reordered, ×β", "loss")]):
    d.node(f"in{i}", 4 + i * 94, 6, 88, 46, [t, s], k, 9.5)
    d.edge(f"in{i}", "enc", "bottom", "top")
d.node("enc", 90, 84, 200, 44, ["Shared encoder f", "CNN-LSTM or Transformer → 256-d"], "model", 10)
d.node("cls", 14, 160, 160, 46, ["Classifier head", "softmax → ℒ_CE"], "metric", 10)
d.node("proj", 206, 160, 160, 46, ["Projection head g", "128-d → ℒ_OAC (τ = 0.1)"], "metric", 10)
d.edge("enc", "cls", "bottom", "top"); d.edge("enc", "proj", "bottom", "top")
d.node("tot", 60, 240, 260, 50, ["ℒ = ℒ_CE + λ · ℒ_OAC", "negatives weighted 1 / α / β  (λ = 1, α = β = 2)"], "neutral", 10)
d.edge("cls", "tot", "bottom", "top"); d.edge("proj", "tot", "bottom", "top")
OAC_B = d

# ---------- Option C: pipeline plus an embedding-space sketch (full text width)
d = Diagram("oac_optionC", 720, 214)
d.group(4, 4, 404, 206, "Batch construction and encoding", fs=11)
d.group(420, 4, 296, 206, "Projection space (what ℒ_OAC asks for)", fs=11)
for i, (t, s, k) in enumerate(inp):
    d.node(f"in{i}", 14, 30 + i * 44, 156, 38, [t, s], k, 10)
    d.edge(f"in{i}", "enc")
d.node("enc", 196, 62, 90, 90, ["Shared", "encoder f", "CNN-LSTM /", "Transformer"], "model", 10)
d.node("cls", 310, 40, 88, 50, ["Classifier", "→ ℒ_CE"], "metric", 10)
d.node("proj", 310, 124, 88, 50, ["Projection g", "→ ℒ_OAC"], "metric", 10)
d.edge("enc", "cls"); d.edge("enc", "proj")
d.node("za", 548, 92, 44, 30, ["anchor"], "data", 10)
d.node("zp", 440, 92, 56, 30, ["positive"], "data", 10)
d.node("zs", 640, 40, 68, 30, ["allied (α)"], "loss", 10)
d.node("zo", 640, 150, 68, 30, ["reordered (β)"], "loss", 10)
d.edge("za", "zp", "left", "right", label="pull")
d.edge("za", "zs", "right", "left", label="push", dashed=True, color="#d55181")
d.edge("za", "zo", "right", "left", label="push", dashed=True, color="#d55181")
d.text(430, 176, 280, 30, "ℒ = ℒ_CE + λ·ℒ_OAC,  λ = 1,  α = β = 2,  τ = 0.1", fs=10, italic=True)
OAC_C = d

widths = dict(framework_optionA=7.0, framework_optionB=3.45, framework_optionC=7.0,
              oac_optionA=3.45, oac_optionB=3.45, oac_optionC=7.0)
for dg in (FRAME_A, FRAME_B, FRAME_C, OAC_A, OAC_B, OAC_C):
    dg.to_drawio(os.path.join(OUT, dg.name + ".drawio"))
    dg.to_png(os.path.join(OUT, dg.name), widths[dg.name])
print("ok")
