# Does Temporal Order Matter? Order Sensitivity of Deep Raga Classifiers

**When a deep model recognises a raga from a pitch contour, what has it actually learned?**

This repository contains a single, self-contained notebook that probes trained raga classifiers with controlled
test-time perturbations, along with the raw per-run results and the code used to draw all of the paper's
charts, tables and diagrams. It is an evaluation study: rather than proposing a new architecture, it measures at what
time scale temporal order matters to existing classical and deep models.

## Key findings

On the CompMusic raga recognition features (Carnatic: 40 ragas; Hindustani: 30 ragas; recording-disjoint 5-fold
cross-validation, 3 seeds):

- **Order matters only at short time scales.** For the Carnatic CNN-LSTM, reordering
  half-second pieces cuts accuracy by about half relative to the cut-only control, while reordering 5 s or 10 s
  pieces changes it by under three percent.
- **Deep models use local melodic movement.** Time reversal and within-segment shuffling hurt them substantially,
  and they respond more strongly than pitch-distribution baselines to splices from an allied raga.
- **An order-aware contrastive objective does not help.** Rewarding sensitivity to reordering raises order
  sensitivity but lowers clip accuracy (Carnatic CNN-LSTM 0.789 to 0.735) and allied-raga separation.
- **Split protocol matters.** Random-clip splits inflate accuracy by 7–10 points over recording-disjoint splits.

| Model (recording-disjoint, 30 s clips) | Carnatic clip acc. | Hindustani clip acc. |
|---|---|---|
| PCD + SVM | 0.524 | 0.688 |
| PCDD + SVM | 0.613 | 0.756 |
| TDMS + kNN | 0.541 | 0.709 |
| CNN-LSTM (cross-entropy) | **0.789** | **0.845** |
| Transformer (cross-entropy) | 0.739 | 0.813 |

Full tables are in `results/summary.md` and `results/tables/`.

## Experiments

| ID | Experiment | Question answered |
|---|---|---|
| E0 | Data audit | Dataset statistics, raga similarity, hard raga pairs |
| E1 | Classical baselines | PCD + SVM, PCDD (dyad) + SVM, TDMS-style surface + kNN |
| E2 | Deep models | CNN-LSTM and Transformer, cross-entropy versus order-aware contrastive (OAC) training |
| E3 | Order sensitivity | Segment shuffles, cut-only control, reversal, within-segment shuffle, allied-raga splice with same-raga control |
| E4 | Hard-pair discrimination | Pairwise accuracy on statistically similar raga pairs |
| E5 | Split leakage | Random-clip versus recording-disjoint versus artist-disjoint splits |
| E6 | Ablations | Negative types, uniform cuts, loss weight, shuffle segment length, augmentation-only control |
| E7 | Context length | Accuracy versus clip length |
| E8 | Statistics | Fold/seed means, corrected resampled t-test, Wilcoxon and exact McNemar tests |
| E10 | Representation analysis | Hard-pair silhouette in embedding space |

## Order-aware contrastive objective (tested as a hypothesis)

Each anchor clip is paired with positives (same raga, different recording, different artist when available) and
three kinds of negatives: ordinary negatives, same-scale negatives (the most similar ragas by pitch-class
distribution, weight α) and an order negative (the anchor's own segments reordered, weight β):

```
L = L_CE + λ · L_OAC
L_OAC = −(1/|B|) Σ_i (1/|P(i)|) Σ_{p∈P(i)} log[ exp(s_ip/τ) / ( exp(s_ip/τ) + Σ_{n∈N(i)} w_n exp(s_in/τ) ) ]
```

where `s` is cosine similarity and `w_n ∈ {1, α, β}`. Default settings: temperature 0.1, loss weight 1, and both
negative weights 2. The loss is order-sensitive on purpose, so it checks whether rewarding order during training
helps recognition. In our experiments it
does not. Built-in controls:

- **Uniform cuts:** every clip in a training batch shares one set of cut points; only the order negative is
  reordered, so join discontinuities cannot identify it.
- **Cut-only control:** every shuffle test is paired with the same cuts without reordering.
- **Shared perturbations:** every model is evaluated on identical perturbed clips, so comparisons are paired.

## Data

| Collection | Role | Content used | License |
|---|---|---|---|
| [Indian Art Music Raga Recognition Dataset (features)](https://zenodo.org/record/7278506) | Training and evaluation | Hindustani: 300 recordings, 30 ragas. Carnatic: 480 recordings, 40 ragas. Pitch and tonic only | See Zenodo page |

Please cite the dataset authors when using it.

## Quick start

### Kaggle

1. File → Import Notebook → `raga_order_sensitivity.ipynb`.
2. Settings: Accelerator **GPU**, Internet **On** (downloads happen automatically). Alternatively attach the
   archives or extracted folders as Kaggle datasets; they are found under `/kaggle/input` automatically.
3. Set `PROFILE` in the configuration cell (default `full`), then *Save Version → Save & Run All*.
4. When a session ends, add that version's output as an input to the next session and run again; finished runs
   are skipped.

### Local

```bash
pip install -r requirements.txt
RAGA_PROFILE=smoke jupyter nbconvert --to notebook --execute raga_order_sensitivity.ipynb   # synthetic test
RAGA_PROFILE=full  jupyter nbconvert --to notebook --execute raga_order_sensitivity.ipynb   # real data
```

## Profiles

| Profile | Data | Contents | Approximate time (single T4) |
|---|---|---|---|
| `smoke` | Synthetic | Every code path, tiny settings; results only verify the code | Minutes |
| `core` | Real | E0–E5, CNN-LSTM, 3 seeds, core ablations | About 3 h per tradition |
| `full` | Real | E0–E8, E10, CNN-LSTM and Transformer, 3 seeds | About 11–12 h per tradition |

Times are estimates. Runs are appended to `results/runs.jsonl` and finished runs are skipped, so long profiles are
resumed across sessions; a time budget stops new runs before the session limit.

## Outputs

```
results/
├── runs.jsonl                 # one JSON line per run with metrics for every condition
├── data_audit.json            # dataset statistics and resolved file layout
├── raga_similarity_<trad>.csv # Jensen-Shannon distances between raga pitch-class distributions
├── hard_pairs_<trad>.json     # statistical and candidate allied pairs
├── embeddings/                # test-set embeddings (first fold and seed) for the representation analysis
├── tables/                    # CSV tables t1–t9
├── figures/                   # PNG figures
└── summary.md                 # all tables in Markdown
```

| Table | Content |
|---|---|
| t1 | Main results (accuracy, macro-F1, hard-pair accuracy, hard-pair silhouette) |
| t2 | Order Sensitivity Index and confidence drop per perturbation |
| t3 | Order effect beyond cut artefacts; splice effect |
| t4 | Split leakage |
| t5 | Ablations |
| t6 | Context length |
| t7 | Paired significance tests |
| t9 | Pairwise accuracy for every statistical hard pair |

## Repository structure

```
.
├── raga_order_sensitivity.ipynb   # the complete experimental pipeline
├── requirements.txt
├── results/                       # released results of the full run (see Outputs)
└── paper_figures/
    ├── make_figures.py            # data figures from results/runs.jsonl
    ├── make_fig5_options.py       # OAC-vs-CE paired-difference figure
    ├── make_diagrams.py           # study-design and OAC diagrams (draw.io + PNG)
    ├── diagram_engine.py
    └── diagrams/*.drawio          # editable diagram sources
```

## Reproducing the paper figures

```bash
cd paper_figures
python make_figures.py twocol out          # figures from ../results (fig_perturb also needs ../cache from the notebook)
python make_fig5_options.py out            # optionC_heat_table.png is the paper's OAC-vs-CE figure
python make_diagrams.py out                # diagrams; open the .drawio files in diagrams.net to edit
```

## Reproducibility

Folds are stratified and seeded; recording-disjoint folds are the primary protocol. Seeds are set for Python,
NumPy and PyTorch; cuDNN LSTM kernels are not bit-for-bit deterministic, so results are reported as mean ±
standard deviation over folds and seeds. Hyperparameters are fixed in the configuration cell; early stopping uses a
validation split carved from training recordings only. Perturbations depend only on tradition, split, fold and
condition, so every model sees identical test inputs.

## License

Add a license of your choice before publishing (for example MIT for the code). Each dataset has its own license;
see the table above.
