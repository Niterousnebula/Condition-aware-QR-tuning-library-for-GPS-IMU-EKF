"""python -m qrlib.report [--root results/main] : the paper's tables and figures from finished runs.

Reads every finished seed under --root (results/main/seed_<s>/<dataset>/) and, when they exist, the ablation
scenarios next to it (initmode, delta, noslow, onestep, narrowq), and writes <root>/paper/:
  tables/  main, gains, ablation, init, llm_cost, detector  (.md and .tex; mean +- std over seeds)
  figures/ fig1_pipeline ... fig7_initialization     (.png and .pdf)
  captions.md
Time plots use the first seed and the LLM builder (else the first builder found). Shaded bands are the GPS
sections exactly. Error traces on log axes are cut at 1 cm (the axis floor), not clamped to it.
Colours: builders in the reference palette's first three slots (blue LLM, orange random, aqua GWO, which
pass the colour-vision checks for all pairs); references in neutral inks with their own dash patterns;
GPS sections in paper 1's section colours.
"""
import argparse
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch  # noqa: E402

from . import config as C, data as D  # noqa: E402

INK = {"primary": "#0b0b0b", "secondary": "#52514e", "muted": "#8a8984", "grid": "#e8e7e3"}
SERIES = {"llm": "#2a78d6", "gwo": "#1baf7a", "bo": "#8a4fd3",
          "static_bo": "#a8742a",
          "no_filter": "#e34948", "static": "#eda100"}
REF = {"theta0": dict(color=INK["secondary"], ls=(0, (4, 2)))}
SECTION = {"5 m": "#e6ab02", "15 m": "#e7298a", "outage": "#7570b3"}         # paper 1's section colours
SECTION_LABEL = {"5 m": "5 m GPS noise", "15 m": "15 m GPS noise", "outage": "GPS outage"}
BUILDER = {"llm": "LLM", "gwo": "GWO", "bo": "BO"}
DS = {"inavwhu/playground00_outages_s0": "i2Nav-Robot playground00", "inavwhu/street00_outages_s0": "i2Nav-Robot street00",
      "rig/carA_outages_s0": "Rig car A", "rig/carB_outages_s0": "Rig car B", "rig/carC_outages_s0": "Rig car C"}
METRICS = [("rmse_heavy_15m", "15 m section"), ("rmse_outside", "Normal GPS"), ("rmse_recovery_30s", "30 s from the first fix after the outage"),
           ("rmse_outage", "Outage"), ("nis_over_dof", "NIS / dof")]
# the benchmark (Table 1): every tuner's system at the three GPS sections; the 5 m section lies in the training
# part, so its number is in-sample (the library was tuned on those fixes, never on their truth)
M5 = ("rmse_moderate_5m", "5 m section (training part)")
BENCH_METRICS = [M5, ("rmse_heavy_15m", "15 m section"), ("rmse_outage", "Outage")]
FIG_SEED = 0                   # figures and the detector table show one seed: the lowest in the root (set in main)


def style():
    plt.rcParams.update({
        "font.family": "DejaVu Sans", "font.size": 8, "axes.titlesize": 8, "axes.labelsize": 8,
        "legend.fontsize": 7, "xtick.labelsize": 7, "ytick.labelsize": 7, "axes.edgecolor": INK["muted"],
        "axes.labelcolor": INK["secondary"], "xtick.color": INK["secondary"], "ytick.color": INK["secondary"],
        "axes.titlecolor": INK["primary"], "text.color": INK["primary"], "axes.grid": True,
        "grid.color": INK["grid"], "grid.linewidth": 0.5, "axes.spines.top": False, "axes.spines.right": False,
        "axes.axisbelow": True, "lines.linewidth": 1.1, "figure.facecolor": "white", "axes.facecolor": "white",
        "savefig.dpi": 300, "legend.frameon": False, "figure.constrained_layout.use": True})


def save(fig, out, name):
    for ax in fig.axes:                                # log axes: label the decades only
        for axis, sc in ((ax.xaxis, ax.get_xscale()), (ax.yaxis, ax.get_yscale())):
            if sc == "log":
                axis.set_minor_formatter(matplotlib.ticker.NullFormatter())
    for ext in ("png", "pdf"):
        fig.savefig(out / f"{name}.{ext}")
    plt.close(fig)


def top_legend(fig, axes, ncol=4):
    """One legend for the figure, above the panels (collected from every axis, first label wins)."""
    seen = {}
    for ax in np.ravel(axes):
        for h, lab in zip(*ax.get_legend_handles_labels()):
            seen.setdefault(lab, h)
    fig.legend(seen.values(), seen.keys(), loc="outside upper center", ncol=ncol)


def highlight(ax, sections, kinds=("5 m", "15 m", "outage"), t0=0.0, labels=None):
    """Shade the GPS sections (exact start and end)."""
    for s in sections:
        k = "outage" if s["kind"] == "outage" else f"{s['sigma_h_m']:.0f} m"
        if k not in kinds:
            continue
        a, b = s["t_start_s"] - t0, s["t_end_s"] - t0
        lab = SECTION_LABEL[k] if labels is None or k not in labels else None
        if labels is not None:
            labels.add(k)
        ax.axvspan(a, b, color=SECTION[k], alpha=0.16, lw=0, zorder=0, label=lab)


def truth_err(data, t, pos):
    tt, pt = data["t_true"], data["p_true"]
    m = (t >= tt[0]) & (t <= tt[-1])
    p = np.column_stack([np.interp(t, tt, pt[:, i]) for i in range(2)])
    e = np.hypot(*(pos[:, :2] - p).T)
    return np.where(m, e, np.nan)


def mean_std(v):
    """Mean ± std over the draws; draws on which the filter diverged (inf) are counted, not averaged."""
    v = np.asarray(v, dtype=float)
    div = f" (diverged {int(np.isinf(v).sum())}/{int((~np.isnan(v)).sum())})" if np.isinf(v).any() else ""
    v = v[np.isfinite(v)]
    if not len(v):
        return "diverged" if div else "–"
    sd = v.std(ddof=1) if len(v) > 1 else 0.0
    return (f"{v.mean():.2f}" if sd < 0.005 else f"{v.mean():.2f} ± {sd:.2f}") + div  # deterministic: no +- 0.00


# ------------------------------------------------------------------ loading
def load(root):
    rows, init = [], []
    for run, _, _ in finished_runs(root):
        seed = int(run.parent.name.split("_")[1])
        rows.append(pd.read_csv(run / "metrics.csv").assign(seed=seed, run=str(run)))
        if (run / "init.csv").exists():
            init.append(pd.read_csv(run / "init.csv").assign(seed=seed))
    met = pd.concat(rows, ignore_index=True) if rows else pd.DataFrame()
    ini = pd.concat(init, ignore_index=True) if init else pd.DataFrame()
    return met, ini


def builders_in(met):
    found = {m.split("(")[-1].rstrip(")") for m in met.method if m.startswith("Library (")}
    return [b for b in ("llm", "gwo", "bo") if b in found]


def is_smoke(root):
    return root.parent.name == "results_smoke"


def finished_runs(root, seed="*"):
    """(run folder, drive, builders) of every run the tables and figures use: finished under the current design
    (runs.run_json), on a current drive and, except in a smoke run, on a reported draw. The one reader of run
    folders, so every table and figure covers the same runs."""
    from .runs import run_json
    for run in sorted(root.glob(f"seed_{seed}/*")):
        r = run_json(run)
        if r is None or (not is_smoke(root) and int(run.parent.name.split("_")[1]) not in C.SEEDS):
            continue
        ds = pd.read_csv(run / "metrics.csv").dataset.iloc[0]
        if ds in C.DATASETS:
            yield run, ds, r.get("builders", [])


def ablation_roots(root):
    """The ablation scenarios next to the main one (results[_smoke]/<scenario>/)."""
    return {k: root.parent / k for k in ("initmode", "delta", "noslow", "onestep", "narrowq")}


# ------------------------------------------------------------------ tables
def write_table(df, out, name, title):
    md = f"## {title}\n\n" + df.to_markdown(index=False) + "\n"
    (out / f"{name}.md").write_text(md, encoding="utf-8")
    cols = "l" * 2 + "r" * (df.shape[1] - 2)
    tex = df.to_latex(index=False, column_format=cols, escape=True).replace("±", r"$\pm$")
    (out / f"{name}.tex").write_text(tex.replace("\\toprule", "\\toprule").replace("–", "--"), encoding="utf-8")
    return md


FULL, FULL_GWO, PLAIN = "Library + online update (llm)", "Library + online update (gwo)", "Static (gwo)"
FULL_BO, PLAIN_BO = "Library + online update (bo)", "Static (bo)"
THETA0 = "Baseline THETA0"
DETECTOR_R = "Detector R (no tuning)"            # evaluate.DETECTOR_R
# the five methods of the main comparison, in table order
BENCH = [("Raw GPS", "Raw GPS"), (THETA0, "Default EKF (THETA0)"), (FULL_GWO, "GWO system"),
         (FULL_BO, "BO system"), (FULL, "LLM system")]
# controls: the same tuners without the suite (one GPS-only tuned Q/R for the drive), and the detector's R alone
CONTROLS = [(PLAIN, "GWO, one Q/R (no suite)"), (PLAIN_BO, "BO, one Q/R (no suite)"),
            (DETECTOR_R, "Detector R, no tuning")]
LABEL = dict(BENCH + CONTROLS)
# per-drive effects: (method, reference)
PAIRS = ((FULL_GWO, THETA0), (FULL_BO, THETA0), (FULL, THETA0), (FULL, FULL_GWO), (FULL, FULL_BO),
         (FULL_GWO, PLAIN), (FULL_BO, PLAIN_BO), (FULL, DETECTOR_R))
# the primary family, named before the run (15 tests, Holm): each system against the default EKF, and the LLM
# against the other tuners, at the three GPS sections
PRIMARY = PAIRS[:5]
PRIMARY_METRICS = tuple(BENCH_METRICS)


def pair_name(a, r):
    return f"{LABEL.get(a, a)} vs {LABEL.get(r, r)}"


def log_ratio(met, ds, a, r, col):
    """log(RMSE of a / RMSE of r) per noise draw of one drive (paired by draw)."""
    d = met[(met.dataset == ds) & met.method.isin([a, r])].pivot_table(index="seed", columns="method", values=col)
    if a not in d or r not in d:
        return np.array([])
    d = d[[a, r]].dropna()
    d = d[(d[a] > 0) & (d[r] > 0)]
    return np.log(d[a] / d[r]).to_numpy()


def reduction(lr):
    """Mean log ratio -> RMSE reduction in % (positive = lower error), with its t-based 95 % interval."""
    from scipy.stats import t as student
    if not np.isfinite(lr).all():
        return "a filter diverged"
    m = lr.mean()
    if len(lr) < 2:
        return f"{100 * (1 - np.exp(m)):+.0f} %"
    h = student.ppf(0.975, len(lr) - 1) * lr.std(ddof=1) / np.sqrt(len(lr))
    return f"{100 * (1 - np.exp(m)):+.0f} % [{100 * (1 - np.exp(m + h)):+.0f}, {100 * (1 - np.exp(m - h)):+.0f}]"


def table_effects(met):
    """Per drive and metric: the RMSE reduction of each pair (geometric mean ratio over the noise draws, 95 %
    t-interval over the draws). The draws re-noise one trajectory, so the interval is over GPS noise and search
    only; the drives are the independent units (table_tests)."""
    out = []
    for ds in [x for x in C.DATASETS if x in set(met.dataset)]:
        for col, lab in [M5] + METRICS[:4]:
            row = {"Drive": DS.get(ds, ds), "Metric": lab}
            for a, r in PAIRS:
                lr = log_ratio(met, ds, a, r, col)
                row[pair_name(a, r)] = reduction(lr) if len(lr) else "–"
            out.append(row)
    return pd.DataFrame(out)


def holm(p):
    """Holm-adjusted p-values (step-down, monotone)."""
    p = np.asarray(p, float)
    order = np.argsort(p)
    adj, run = np.empty_like(p), 0.0
    for rank, i in enumerate(order):
        run = max(run, min(1.0, (len(p) - rank) * p[i]))
        adj[i] = run
    return adj


def table_tests(met):
    """The primary family: the drive is the unit (its mean log ratio over the draws); one-sample t-test of those
    means against 0 across the drives, Holm-adjusted over the family. Also by data set (i2Nav-Robot, rig)."""
    from scipy.stats import ttest_1samp
    dss = [x for x in C.DATASETS if x in set(met.dataset)]
    rows = []
    for a, r in PRIMARY:
        for col, lab in PRIMARY_METRICS:
            per = {ds: log_ratio(met, ds, a, r, col) for ds in dss}
            means = np.array([v.mean() for v in per.values() if len(v)])
            if len(means) < 2:
                continue
            p = ttest_1samp(means, 0.0).pvalue
            row = {"Comparison": pair_name(a, r), "Metric": lab, "All drives": reduction(means),
                   "Drives improved": f"{int((means < 0).sum())}/{len(means)}", "p": p}
            for group, key in (("i2Nav-Robot", "inavwhu/"), ("Rig", "rig/")):
                g = np.array([per[d].mean() for d in dss if d.startswith(key) and len(per[d])])
                row[group] = reduction(g) if len(g) else "–"
            rows.append(row)
    if not rows:
        return pd.DataFrame()
    d = pd.DataFrame(rows)
    d["p (Holm)"] = holm(d.p)
    d["p"] = d.p.map(lambda v: f"{v:.3f}")
    d["p (Holm)"] = d["p (Holm)"].map(lambda v: f"{v:.3f}")
    return d


def table_main(met, builders, rows=None, cols=None):
    cols = BENCH_METRICS if cols is None else cols
    out = []
    for ds in [x for x in C.DATASETS if x in set(met.dataset)]:
        d = met[met.dataset == ds]
        for m, name in (BENCH if rows is None else rows):
            r = d[d.method == m]
            if r.empty:
                continue
            out.append({"Drive": DS.get(ds, ds), "Method": name,
                        **{lab: mean_std(r[c]) if c in r else "–" for c, lab in cols}})
    return pd.DataFrame(out)


def table_ablation(met, roots, b):
    out = []
    variants = [("Full LLM system", None, f"Library + online update ({b})"),
                ("Without online update", None, f"Library ({b})"),
                ("One Q/R for the whole drive (no library, no online update)", None, f"Static ({b})"),
                # these two have no online update: compare them with "Without online update", not the full system
                ("Without plausibility filter (no online update)", None, f"Library, no plausibility filter ({b})"),
                ("True condition instead of detector (no online update; upper bound)", None,
                 f"Library, true condition ({b})"),
                ("Initialization mode instead of offline build", "initmode", f"Library + online update ({b})"),
                ("Displacement score instead of innovation score", "delta", f"Library + online update ({b})"),
                ("Without the slow loop (long-coast re-rank)", "noslow", f"Library + online update ({b})"),
                ("One-step score (no simulated dropouts)", "onestep", f"Library + online update ({b})"),
                ("Q over THETA0 +- 1 decade (not +- 3)", "narrowq", f"Library + online update ({b})")]
    other = {k: load(r)[0] for k, r in roots.items() if r.exists()}
    draws = lambda s: ", ".join(str(int(x)) for x in sorted(set(s)))

    def row(ds, name, r):
        out.append({"Drive": DS.get(ds, ds), "Variant": name,
                    **{lab: mean_std(r[c]) for c, lab in METRICS[:4]}, "Draws": draws(r.seed)})

    for ds in met.dataset.unique():
        sep = [(n, s, m) for n, s, m in variants if s is not None and s in other and not other[s].empty
               and not other[s][(other[s].dataset == ds) & (other[s].method == m)].empty]
        for name, src, m in variants:              # variants inside the main run: every reported draw
            r = met[(met.dataset == ds) & (met.method == m)]
            if src is None and not r.empty:
                row(ds, name, r)
        if sep:                                    # separate runs (fewer draws): next to the full system on those draws
            seeds = set().union(*(other[s][other[s].dataset == ds].seed for _, s, _ in sep))
            r = met[(met.dataset == ds) & (met.method == variants[0][2]) & met.seed.isin(seeds)]
            if not r.empty:
                row(ds, f"{variants[0][0]}, same draw{'s' if len(seeds) > 1 else ''}", r)
            for name, src, m in sep:
                d = other[src]
                row(ds, name, d[(d.dataset == ds) & (d.method == m)])
    return pd.DataFrame(out)


def table_init(ini, builders):
    if ini.empty:
        return pd.DataFrame()
    cols = [("train_rmse_all", "Whole period"), ("train_rmse_moderate_5m", "5 m section"),
            ("train_rmse_moderate_5m_first10s", "First 10 s of it"), ("train_rmse_outside", "Normal GPS")]
    out = []
    for ds in ini.dataset.unique():
        for m in ["THETA0"] + [f"Initialization mode ({b})" for b in builders]:
            r = ini[(ini.dataset == ds) & (ini.method == m)]
            if not r.empty:
                out.append({"Drive": DS.get(ds, ds), "Method": m, **{lab: mean_std(r[c]) for c, lab in cols}})
    return pd.DataFrame(out)


def table_llm(root):
    out = []
    for run, ds, builders in finished_runs(root):
        f, g = run / "library_llm.json", run / "online_llm.json"
        if "llm" not in builders or not f.exists():
            continue
        lib = json.loads(f.read_text())
        logs = [e for v in [*lib["library"].values(), lib["static"]] for e in v.get("llm_log") or []]
        if g.exists():
            on = json.loads(g.read_text())
            logs += [e for v in on["library"].values() if "online_at_s" in v for e in v.get("llm_log") or []]
        if not logs:
            continue
        K = C.BUILD_K
        out.append({"dataset": ds, "calls": len(logs), "tokens_in": np.mean([e["tokens_in"] for e in logs]),
                    "tokens_out": np.mean([e["tokens_out"] for e in logs]),
                    "parsed": sum(e["n_parsed"] for e in logs) / max(1, sum(e.get("n_asked", K) for e in logs)),
                    "seconds": np.mean([e.get("seconds", np.nan) for e in logs]),
                    "total_min": np.nansum([e.get("seconds", np.nan) for e in logs]) / 60})
    if not out:
        return pd.DataFrame()
    d = pd.DataFrame(out)
    return pd.DataFrame([{"Drive": DS.get(ds, ds), "LLM calls per run": mean_std(g.calls),
                          "Prompt tokens per call": mean_std(g.tokens_in), "Reply tokens per call": mean_std(g.tokens_out),
                          "Settings parsed": f"{100 * g.parsed.mean():.0f} %", "Seconds per call": mean_std(g.seconds),
                          "LLM minutes per run": mean_std(g.total_min)} for ds, g in d.groupby("dataset")])


def table_tuner_cost(root):
    """What each tuner spent per run (library, static entry and online updates): candidates scored by the fast
    score, coasting runs of the slow loop (and the LLM's coasting hints), and search wall-clock minutes."""
    out = []
    for run, ds, builders in finished_runs(root):
        for b in builders:
            f, g = run / f"library_{b}.json", run / f"online_{b}.json"
            if not f.exists():
                continue
            lib = json.loads(f.read_text())
            es = list(lib["library"].values()) + [lib["static"]]
            if g.exists():
                es += [v for v in json.loads(g.read_text())["library"].values() if "online_at_s" in v]
            out.append({"dataset": ds, "b": b, "cand": sum(e.get("n_evals", 0) for e in es),
                        "coast": sum(e.get("n_coast_runs", 0) for e in es),
                        "min": sum(e.get("seconds", 0.0) for e in es) / 60})
    if not out:
        return pd.DataFrame()
    d = pd.DataFrame(out)
    return pd.DataFrame([{"Drive": DS.get(ds, ds), "Tuner": BUILDER.get(b, b), "Candidates scored": mean_std(x.cand),
                          "Coasting runs": mean_std(x.coast), "Search minutes": mean_std(x["min"])}
                         for (ds, b), x in d.groupby(["dataset", "b"], sort=False)])


def onset_delay(t_dec, det, true_label, t_start):
    i0 = np.searchsorted(t_dec, t_start)
    hit = np.flatnonzero(np.asarray(det[i0:]) == true_label)
    return float(t_dec[i0 + hit[0]] - t_start) if len(hit) else np.nan


def table_detector(root):
    out = []
    for run, ds, _ in finished_runs(root, FIG_SEED):
        tr, it = run / "traces.npz", run / "init_traces.npz"
        _, sections = D.load(D.draw_of(ds, FIG_SEED))
        z = np.load(tr)
        agree = np.mean(z["labels_detected"] == z["labels_true"])
        row = {"Drive": DS.get(ds, ds), "Agreement, test part": f"{100 * agree:.1f} %"}
        if it.exists():
            zi = np.load(it)
            orc = np.array(D.oracle(sections, zi["t_dec"]))
            row["Agreement, initialization"] = f"{100 * np.mean(zi['labels_detected'] == orc):.1f} %"
            s5 = sections[0]
            row["Onset delay, 5 m (s)"] = f"{onset_delay(zi['t_dec'], zi['labels_detected'], D.noise_label(s5['sigma_h_m']), s5['t_start_s']):.0f}"
        s15 = sections[1]
        row["Onset delay, 15 m (s)"] = f"{onset_delay(z['t_dec'], z['labels_detected'], D.noise_label(s15['sigma_h_m']), s15['t_start_s']):.0f}"
        row["Without trigger, 15 m (s)"] = f"{onset_delay(z['t_dec'], z['labels_no_filter'], D.noise_label(s15['sigma_h_m']), s15['t_start_s']):.0f}"
        out.append(row)
    return pd.DataFrame(out)


# ------------------------------------------------------------------ figures
def fig_pipeline(out):
    """The filter (top row) and the tuning (bottom row); the suite's four additions are the filled boxes."""
    fig, ax = plt.subplots(figsize=(7.0, 3.1))
    ax.set_axis_off()
    ax.set_xlim(0, 11)
    ax.set_ylim(0, 4.75)
    suite = dict(fc="#f1f0ec", ec=INK["primary"], lw=1.2)

    def box(x, y, w, h, text, fc="white", ec=INK["muted"], lw=0.8, bold=None):
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.08", fc=fc, ec=ec, lw=lw))
        if bold:                                   # first line in bold: the addition's name
            ax.text(x + w / 2, y + h - 0.12, bold, ha="center", va="top", fontsize=7, weight="bold")
            ax.text(x + w / 2, y + (h - 0.3) / 2, text, ha="center", va="center", fontsize=6.5, color=INK["primary"])
        else:
            ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=7, color=INK["primary"])

    def arrow(a, b, text=None, rad=0.0, dx=0.0, dy=0.1, ha="center"):
        ax.add_patch(FancyArrowPatch(a, b, arrowstyle="-|>", mutation_scale=8, color=INK["secondary"], lw=0.8,
                                     connectionstyle=f"arc3,rad={rad}"))
        if text:
            ax.text((a[0] + b[0]) / 2 + dx, (a[1] + b[1]) / 2 + dy, text, ha=ha, fontsize=6, color=INK["secondary"])

    # filter
    box(0.1, 2.45, 1.3, 0.9, "GPS fixes")
    box(2.6, 3.75, 3.6, 0.85, "soft jump gate: R raised to each fix's jump;\njump trigger switches the entry (4 of 7)",
        bold="Plausibility filter", **suite)
    box(2.0, 2.4, 2.0, 1.0, "Condition detector\nnoise level over 15 s,\nGPS fixes only")
    box(4.9, 2.4, 2.1, 1.0, "one Q/R setting\nper GPS condition", bold="Condition library", **suite)
    box(7.7, 2.4, 2.0, 1.0, "16-state EKF\nQ/R in force")
    box(7.95, 0.3, 1.5, 0.85, "IMU\n(accel, gyro)")
    arrow((1.4, 2.9), (2.0, 2.9))
    arrow((4.0, 2.9), (4.9, 2.9), "condition")
    arrow((7.0, 2.9), (7.7, 2.9), "Q, R")
    arrow((9.7, 2.9), (10.9, 2.9))
    ax.text(10.9, 3.02, "position", ha="right", fontsize=7, color=INK["secondary"])
    arrow((0.75, 3.35), (2.6, 4.17), rad=-0.25)
    arrow((5.6, 3.75), (5.6, 3.4), "switch", dx=0.08, dy=-0.04, ha="left")
    arrow((6.2, 4.17), (8.7, 3.4), "gated fixes", rad=-0.25, dx=1.05, dy=0.17, ha="left")
    arrow((8.7, 1.15), (8.7, 2.4))
    # tuning
    ax.add_patch(FancyBboxPatch((0.1, 0.15), 7.3, 1.35, boxstyle="round,pad=0.02,rounding_size=0.08", fc="white",
                                ec=INK["muted"], lw=0.8, ls=(0, (3, 2))))
    ax.text(1.2, 0.82, "Tuner: GWO or\nthe LLM proposes\nQ/R settings, scored\non GPS fixes only", ha="center",
            va="center", fontsize=6.5)
    box(2.4, 0.3, 2.35, 1.05, "offline, training part:\nnear-best candidates\nre-ranked by a 30 s coast",
        bold="Slow loop", **suite)
    box(4.95, 0.3, 2.3, 1.05, "a new condition: instant R\nfrom the detector, then an\nR search after 20 s",
        bold="Online update", **suite)
    arrow((0.75, 2.45), (0.75, 1.5), "fixes", dx=0.08, dy=-0.04, ha="left")
    arrow((4.3, 1.35), (5.2, 2.4), "entries", dx=-0.1, dy=0.0, ha="right")
    arrow((6.4, 1.35), (6.4, 2.4), "new entry", dx=0.08, dy=-0.04, ha="left")
    save(fig, out, "fig1_pipeline")


def detector_series(run, ds):
    _, sections = D.load(D.draw_of(ds, FIG_SEED))
    z, zi = np.load(run / "traces.npz"), np.load(run / "init_traces.npz")
    t = np.concatenate([zi["t_dec"], z["t_dec"]])
    sig = np.concatenate([zi["sigma_h"], z["sigma_h"]])
    det = np.concatenate([zi["labels_detected"], z["labels_detected"]])
    tru = np.array(D.oracle(sections, t))
    return t, sig, det, tru, sections


LEVELS = ["nominal", "recovery", "moderate", "heavy", "extreme", "outage"]


def fig_detector(root, out):
    runs = [r for r, _, _ in finished_runs(root, FIG_SEED)]
    if not runs:
        return
    fig, axes = plt.subplots(2 * len(runs), 1, figsize=(7.0, 2.3 * len(runs)), sharex=False,
                             gridspec_kw={"height_ratios": [1.4, 1] * len(runs)})
    for k, run in enumerate(runs):
        ds = pd.read_csv(run / "metrics.csv").dataset.iloc[0]
        t, sig, det, tru, sections = detector_series(run, ds)
        a1, a2 = axes[2 * k], axes[2 * k + 1]
        a2.sharex(a1)
        a1.tick_params(labelbottom=False)
        highlight(a1, sections)
        a1.plot(t, np.where(np.isfinite(sig), np.maximum(sig, 1e-2), np.nan), color=INK["primary"], lw=0.7,
                label="estimated GPS noise $\\sigma_h$")
        for name, edge in C.NOISE_BINS[:-1]:
            a1.axhline(edge, color=INK["muted"], lw=0.6, ls=(0, (2, 2)))
            a1.text(t[-1], edge, f" {name} < {edge:g} m", fontsize=6, color=INK["secondary"], va="bottom", ha="right")
        a1.set_yscale("log")
        a1.set_ylabel("$\\sigma_h$ (m)")
        a1.set_title(DS.get(ds, ds), loc="left")
        y = lambda labs: np.array([LEVELS.index(v) for v in labs])
        highlight(a2, sections, labels=set(SECTION))
        a2.step(t, y(tru), where="post", color=INK["secondary"], ls=(0, (3, 2)), lw=1.0, label="true condition")
        a2.step(t, y(det), where="post", color=SERIES["llm"], lw=1.0, label="detected condition (GPS only)")
        a2.set_yticks(range(len(LEVELS)), LEVELS)
        a2.set_xlabel("time (s)")
    top_legend(fig, axes, ncol=3)
    save(fig, out, "fig2_detector")


def time_runs(root):
    return [(run, ds) for run, ds, _ in finished_runs(root, FIG_SEED)]


def fig_onset(root, out, b):
    runs = time_runs(root)
    if not runs:
        return
    fig, axes = plt.subplots(1, len(runs), figsize=(7.0, 2.4), squeeze=False)
    for ax, (run, ds) in zip(axes[0], runs):
        data, sections = D.load(D.draw_of(ds, FIG_SEED))
        z = np.load(run / "traces.npz")
        t0 = sections[1]["t_start_s"]
        rel = z["t"] - t0
        win = (rel >= -20) & (rel <= 60)
        highlight(ax, sections, kinds=("15 m",), t0=t0)
        ax.axvline(0, color=SECTION["15 m"], lw=1.2, label="15 m noise starts")
        for key, lab, kw in (("Baseline THETA0", "THETA0", REF["theta0"]),
                             (f"Library, no plausibility filter ({b})", "library, no plausibility filter",
                              dict(color=INK["primary"], ls=(0, (5, 1.5, 1, 1.5)), lw=0.9)),
                             (f"Library, true condition ({b})", "library, true condition",
                              dict(color=INK["muted"], ls=(0, (1, 1.2)), lw=1.3)),
                             (f"Library ({b})", f"library, detected condition ({BUILDER[b]})", dict(color=SERIES[b]))):
            if key in z:
                ax.plot(rel[win], truth_err(data, z["t"], z[key])[win], label=lab, **kw)
        ax.set_title(DS.get(ds, ds), loc="left")
        ax.set_xlabel("time since the 15 m section starts (s)")
        ax.set_xlim(-20, 60)
    axes[0][0].set_ylabel("horizontal error (m)")
    top_legend(fig, axes, ncol=3)
    save(fig, out, "fig5_onset")


def fig_test_error(root, out, b):
    runs = time_runs(root)
    if not runs:
        return
    fig, axes = plt.subplots(len(runs), 1, figsize=(7.0, 1.9 * len(runs)), squeeze=False)
    for ax, (run, ds) in zip(axes[:, 0], runs):
        data, sections = D.load(D.draw_of(ds, FIG_SEED))
        z = np.load(run / "traces.npz")
        highlight(ax, sections, kinds=("15 m", "outage"))
        for key, lab, kw in ((THETA0, LABEL[THETA0], REF["theta0"]),
                             (FULL_GWO, LABEL[FULL_GWO], dict(color=SERIES["gwo"])),
                             (FULL_BO, LABEL[FULL_BO], dict(color=SERIES["bo"])),
                             (FULL, LABEL[FULL], dict(color=SERIES["llm"]))):
            if key in z:
                ax.plot(z["t"], truth_err(data, z["t"], z[key]), label=lab, lw=0.8, **kw)
        ax.set_yscale("log")
        ax.set_ylim(bottom=1e-2)
        ax.set_ylabel("error (m)")
        ax.set_title(DS.get(ds, ds), loc="left")
    axes[-1, 0].set_xlabel("time (s)")
    top_legend(fig, axes, ncol=5)
    save(fig, out, "fig4_test_error")


def fig_library(root, out, builders):
    rows = []
    for run, ds, bs in finished_runs(root):
        for b in bs:
            lib0 = json.loads((run / f"library_{b}.json").read_text())["library"]
            th0 = np.asarray(lib0["nominal"]["history"][0]["theta"])
            for lab, e in json.loads((run / f"online_{b}.json").read_text())["library"].items():
                th = np.asarray(e["theta"])
                rows.append({"dataset": ds, "builder": b, "condition": lab, "dr_xy": th[4] - th0[4],
                             "dr_vel": th[6] - th0[6]})
    if not rows:
        return
    d = pd.DataFrame(rows)
    conds = [c for c in (*C.SEVERITY, "recovery") if c in set(d.condition)]
    conds += sorted(set(d.condition) - set(conds))                  # any other label still gets a column
    dss = [x for x in C.DATASETS if x in set(d.dataset)]
    fig, axes = plt.subplots(1, len(dss), figsize=(7.0, 2.3), squeeze=False, sharey=True)
    for ax, ds in zip(axes[0], dss):
        ax.axhline(0, color=INK["secondary"], ls=(0, (4, 2)), lw=0.8, label="THETA0")
        for k, b in enumerate([x for x in builders if x in set(d.builder)]):
            r = d[(d.dataset == ds) & (d.builder == b)]
            x = np.array([conds.index(c) for c in r.condition]) + (k - 1) * 0.18
            ax.scatter(x, r.dr_xy, s=16, color=SERIES[b], edgecolors="white", linewidths=0.5, label=BUILDER[b])
        ax.set_xticks(range(len(conds)), conds)
        ax.set_title(DS.get(ds, ds), loc="left")
    axes[0][0].set_ylabel("log$_{10}$ R$_{xy}$ above THETA0 (decades)")
    top_legend(fig, axes, ncol=4)
    save(fig, out, "fig6_library")


def fig_init(root, out, builders):
    runs = [r for r, _, _ in finished_runs(root, FIG_SEED)]
    if not runs:
        return
    fig, axes = plt.subplots(len(runs), 1, figsize=(7.0, 1.9 * len(runs)), squeeze=False)
    for ax, run in zip(axes[:, 0], runs):
        ds = pd.read_csv(run / "metrics.csv").dataset.iloc[0]
        data, sections = D.load(D.draw_of(ds, FIG_SEED))
        z = np.load(run / "init_traces.npz")
        highlight(ax, sections, kinds=("5 m",))
        ax.plot(z["t"], truth_err(data, z["t"], z["THETA0"]), lw=0.8, label="THETA0", **REF["theta0"])
        for b in builders:
            if b in z:
                ax.plot(z["t"], truth_err(data, z["t"], z[b]), lw=0.8, color=SERIES[b],
                        label=f"initialization mode ({BUILDER[b]})")
                lib = json.loads((run / f"library_{b}.json").read_text())
                for ev in lib.get("init_events", []):
                    ax.plot([ev["t_s"]], [1.0], marker="|", ms=7, color=SERIES[b], transform=ax.get_xaxis_transform())
        ax.set_yscale("log")
        ax.set_ylim(bottom=1e-2)
        ax.set_ylabel("error (m)")
        ax.set_title(f"{DS.get(ds, ds)} (ticks: re-tunings)", loc="left")
    axes[-1, 0].set_xlabel("time from drive start (s)")
    top_legend(fig, axes, ncol=4)
    save(fig, out, "fig7_initialization")


SHORT = {"30 s from the first fix after the outage": "Recovery (30 s)"}


def fig_headline(met, out, builders):
    colour = {"Raw GPS": INK["muted"], "Baseline THETA0": INK["secondary"], PLAIN: SERIES["static"],
              PLAIN_BO: SERIES["static_bo"], FULL_GWO: SERIES["gwo"], FULL_BO: SERIES["bo"], FULL: SERIES["llm"]}
    methods = [(m, name, colour[m]) for m, name in BENCH if m in set(met.method)]
    dss = [x for x in C.DATASETS if x in set(met.dataset)]
    mets = METRICS[:4]                                 # 15 m, normal GPS, recovery, outage
    fig, axes = plt.subplots(len(mets), len(dss), figsize=(7.0, 1.05 + 0.32 * len(methods) * len(mets)),
                             squeeze=False, sharey=True)
    names = [n for _, n, _ in methods]
    for i, (col, lab) in enumerate(mets):
        for j, ds in enumerate(dss):
            ax = axes[i, j]
            d = met[met.dataset == ds]
            for y, (m, name, c) in enumerate(methods):
                r = d[d.method == m][col].dropna()
                if r.empty:
                    if m == "Raw GPS" and col == "rmse_outage":
                        ax.text(0.02, y, "no fixes", transform=ax.get_yaxis_transform(), va="center", fontsize=6,
                                color=INK["secondary"])
                    continue
                ax.barh(y, r.mean(), height=0.72, color=c, edgecolor="white", linewidth=1.5,
                        xerr=r.std(ddof=1) if len(r) > 1 else None,
                        error_kw=dict(lw=0.8, capsize=2, ecolor=INK["primary"]))
            ax.set_yticks(range(len(names)), names)
            ax.grid(axis="y", visible=False)
            ax.set_xlabel(f"{SHORT.get(lab, lab)} RMSE (m)")
            if i == 0:
                ax.set_title(DS.get(ds, ds), loc="left")
    axes[0, 0].invert_yaxis()                          # shared y: THETA0 on top everywhere
    save(fig, out, "fig3_headline")


CAPTIONS = """# Figure captions

Shaded bands mark the injected GPS sections (5 m noise, 15 m noise, outage), at their exact start and end.
Figures 2, 4, 5 and 7 show one noise draw (the lowest reported, draw {seed}); figures 3 and 6 cover all draws.

- **Fig. 1 (fig1_pipeline)**: the system. Top row, the filter: GPS fixes go to the condition detector (GPS fixes
  only), which selects the library's entry for the EKF. Bottom row, the tuning: GWO, BO or the LLM proposes
  Q/R settings scored on GPS fixes only. Filled boxes are the four additions: the condition library, the
  plausibility filter (soft jump gate: each fix's R raised to its jump; jump trigger switches to a noisier entry), the slow loop
  (offline: near-best candidates re-ranked by a 30 s coast) and the online update (a new condition gets an
  instant R from the detector, then an R search after 20 s).
- **Fig. 2 (fig2_detector)**: estimated GPS noise and the detected condition against the true sections, whole
  drive, noise draw {seed}.
- **Fig. 3 (fig3_headline)**: raw GPS, the default EKF (THETA0) and the GWO, BO and LLM systems: horizontal
  RMSE in the 15 m section, on normal GPS, in the 30 s from the first fix after the outage (recovery) and
  during the outage; mean and standard deviation over the noise draws. Raw GPS has no fixes in the outage.
  Each panel has its own scale (the rig cars run without a motion model, so their outage errors are large).
- **Fig. 4 (fig4_test_error)**: horizontal error over the test part, noise draw {seed}: the default EKF
  (THETA0) and the GWO, BO and LLM systems. Errors below 1 cm are off the axis. Means over all draws: Fig. 3.
- **Fig. 5 (fig5_onset)**: horizontal error at the start of the 15 m section, noise draw {seed} (solid line:
  where the noise starts): THETA0, the library without the plausibility filter, with the true condition, and
  as deployed (detected condition).
- **Fig. 6 (fig6_library)**: the library's horizontal GPS noise setting per condition, in decades above
  THETA0, per tuner and noise draw (R rises with the GPS noise). +3 decades is the search bound.
- **Fig. 7 (fig7_initialization)**: initialization-mode ablation, noise draw {seed}: horizontal error from the
  drive start to the split, THETA0 against the library built while driving; ticks mark re-tunings. Errors
  below 1 cm are off the axis.
"""


def table_wins(met, builders):
    """The headline question per drive and GPS section (descriptive, no test): does each full system beat both
    raw GPS and the default EKF (THETA0)? Mean RMSE over the draws, its reduction against each (positive = lower
    error) and the number of draws on which it beats both. Raw GPS has no position during the outage, so there
    the reference is the default EKF alone."""
    out = []
    for ds in [x for x in C.DATASETS if x in set(met.dataset)]:
        d = met[met.dataset == ds]
        for col, lab in BENCH_METRICS:
            v = d.pivot_table(index="seed", columns="method", values=col)
            if THETA0 not in v:
                continue
            raw = v["Raw GPS"] if "Raw GPS" in v else np.nan * v[THETA0]
            ref = np.fmin(raw, v[THETA0])                  # the stronger reference per draw (fmin skips NaN)
            row = {"Drive": DS.get(ds, ds), "Section": lab,
                   "Raw GPS": f"{raw.mean():.2f}" if raw.notna().any() else "no fixes",
                   "Default EKF": f"{v[THETA0].mean():.2f}"}
            for bd in builders:
                m = f"Library + online update ({bd})"
                if m not in v:
                    continue
                s_, ok = v[m], v[m].notna() & ref.notna()
                g = lambda r: f"{100 * (1 - s_.mean() / r.mean()):+.0f} %" if r.notna().any() else "–"
                row[f"{BUILDER[bd]} system"] = (f"{s_.mean():.2f} (GPS {g(raw)}, EKF {g(v[THETA0])}); "
                                                f"beats both on {int((s_[ok] < ref[ok]).sum())}/{int(ok.sum())} draws")
            out.append(row)
    return pd.DataFrame(out)


README_START, README_END = "<!-- RESULTS:START -->", "<!-- RESULTS:END -->"


def publish(out, tables):
    """For the main results root only: copy the figures (PNG) into docs/figures/ (tracked by git) and write the
    results tables into README.md between the RESULTS markers."""
    docs = C.ROOT / "docs" / "figures"
    docs.mkdir(parents=True, exist_ok=True)
    for f in sorted((out / "figures").glob("*.png")):
        (docs / f.name).write_bytes(f.read_bytes())
    readme = C.ROOT / "README.md"
    s = readme.read_text(encoding="utf-8")
    if README_START not in s or README_END not in s:
        return
    a, b = s.index(README_START) + len(README_START), s.index(README_END)
    readme.write_text(s[:a] + "\n" + tables + "\n" + s[b:], encoding="utf-8")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--root", default=str(C.OUT), help="a results root with seed_<s>/ folders")
    ap.add_argument("--publish", action=argparse.BooleanOptionalAction, default=None,
                    help="write the results into README.md and docs/figures/ (default: only for results/main)")
    a = ap.parse_args()
    root = Path(a.root)
    out = root / "paper"
    (out / "tables").mkdir(parents=True, exist_ok=True)
    (out / "figures").mkdir(parents=True, exist_ok=True)
    style()
    met, ini = load(root)
    if met.empty:
        raise SystemExit(f"no finished runs under {root}")
    global FIG_SEED
    FIG_SEED = int(met.seed.min())
    builders = builders_in(met)
    b = "llm" if "llm" in builders else builders[0]
    init_root = root
    if ini.empty or not ini.method.str.startswith("Initialization mode").any():
        init_root = ablation_roots(root)["initmode"]
    ini_init = load(init_root)[1] if init_root.exists() else pd.DataFrame()
    md = ["# Q/R library: paper tables",
          f"Root: {root}; seeds {', '.join(str(int(x)) for x in sorted(met.seed.unique()))}; main builder {b}.", ""]
    for name, title, df in (("wins", "Does each full system beat raw GPS and the default EKF (THETA0)? Mean RMSE (m) over the "
                                     "noise draws, reduction against each (+ = lower error), draws on which it beats "
                                     "both (outage: the EKF alone, raw GPS has no fixes)", table_wins(met, builders)),
                            ("main", "Benchmark: the GWO, BO and LLM systems at the three GPS sections, horizontal RMSE (m), mean ± "
                                     "std over noise draws (the 5 m section is in the training part: in-sample)",
                             table_main(met, builders)),
                            ("controls", "Controls, test part, horizontal RMSE (m), mean ± std over noise draws",
                             table_main(met, builders, CONTROLS, METRICS)),
                            ("effects", "RMSE reduction (positive = lower error) per drive: geometric mean over the "
                                        "noise draws, 95 % t-interval over the draws", table_effects(met)),
                            ("tests", "Primary comparisons (named before the run): reduction across the 5 drives "
                                      "(each drive's mean over its draws), 95 % t-interval across drives, one-sample "
                                      "t-test across drives, Holm-adjusted over the 15 tests", table_tests(met)),
                            ("tuner_cost", "Search cost per run (library, one-Q/R entry and online updates)",
                             table_tuner_cost(root)),
                            ("ablation", f"Ablations ({BUILDER[b]} builder), test part RMSE (m)",
                             table_ablation(met, ablation_roots(root), b)),
                            ("init", "Initialization-mode ablation: drive start to split, RMSE (m)",
                             table_init(ini_init, builders)),
                            ("llm_cost", "LLM cost", table_llm(root)),
                            ("detector", f"Condition detector (noise draw {FIG_SEED})", table_detector(root))):
        if not df.empty:
            md.append(write_table(df, out / "tables", name, title))
    (out / "tables" / "all.md").write_text("\n".join(md), encoding="utf-8")
    fo = out / "figures"
    fig_pipeline(fo)
    fig_detector(root, fo)
    fig_onset(root, fo, b)
    fig_test_error(root, fo, b)
    fig_library(root, fo, builders)
    fig_init(init_root, fo, builders)
    fig_headline(met, fo, builders)
    (out / "captions.md").write_text(CAPTIONS.format(seed=FIG_SEED), encoding="utf-8")
    if a.publish or (a.publish is None and root.resolve() == C.OUT.resolve()):
        seeds = ", ".join(str(int(x)) for x in sorted(met.seed.unique()))
        tests = table_tests(met)
        blocks = [f"Noise draws {seeds}. Horizontal RMSE in metres, mean ± std over the draws, at the three GPS "
                  "sections: the 5 m section (training part: in-sample, its fixes were used to tune the library, "
                  "never its truth), the unseen 15 m section and the outage (test part).", "",
                  "**Table 1. Benchmark: GWO, BO and LLM systems at 5 m, 15 m and the outage.**", "", table_main(met, builders).to_markdown(index=False), "",
                  "**Table 2. Does each system beat raw GPS and the default EKF (THETA0)?** Descriptive, no test. Mean RMSE over the draws, "
                  "reduction against each (+ = lower error), draws on which it beats both (outage: the EKF alone, "
                  "raw GPS has no fixes).", "", table_wins(met, builders).to_markdown(index=False), "",
                  "**Table 3. Primary tests** (named before the run): RMSE reduction across the drives (each "
                  "drive's geometric mean over its draws; positive = lower error), 95 % t-interval, one-sample "
                  "t-test across drives, Holm-adjusted over the family.", "",
                  tests.to_markdown(index=False) if not tests.empty else "(fewer than two drives)", "",
                  "Per-drive effects, controls, ablations, tuner and LLM cost, detector: "
                  "`results/main/paper/tables/all.md`.", ""]
        for name, cap in (("fig2_detector", "Fig. 2. Detected GPS condition against the true sections"),
                          ("fig3_headline", "Fig. 3. RMSE per drive and method, mean and std over the draws"),
                          ("fig4_test_error", f"Fig. 4. Error over the test part, draw {FIG_SEED}"),
                          ("fig5_onset", "Fig. 5. Onset of the 15 m section, with and without the plausibility filter"),
                          ("fig6_library", "Fig. 6. The library's horizontal GPS variance per condition"),
                          ("fig7_initialization", "Fig. 7. Error during the initialization period")):
            if (fo / f"{name}.png").exists():
                blocks += [f"**{cap}**", "", f"![{cap}](docs/figures/{name}.png)", ""]
        publish(out, "\n".join(blocks))
        print("README results and docs/figures updated")
    print(f"tables and figures in {out}")


if __name__ == "__main__":
    main()
