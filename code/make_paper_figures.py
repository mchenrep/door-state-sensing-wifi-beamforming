#!/usr/bin/env python3
"""Make the paper's PDF figures from derived data (needs matplotlib).

Outputs (default: paper/arxiv/figures/):
  confusion_holdout.pdf  - 24 Nov holdout confusion matrix (final_day3_holdout.json)
  phi_heatmaps.pdf       - phi-by-tone-over-time heatmaps, 24 Nov pair 2 open vs closed
  loso_accuracy.pdf      - per-capture leave-one-capture-out accuracy (final_loso.json)
"""
import argparse, csv, json, math
from collections import defaultdict
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import hsv_to_rgb
import numpy as np

plt.rcParams.update({"font.size": 8, "font.family": "serif", "pdf.fonttype": 42})

def confusion(res, out):
    m = res["confusion_matrix_actual_rows_predicted_columns"]
    labs = ["closed", "open"]
    a = np.array([[m[r][c] for c in labs] for r in labs])
    fig, ax = plt.subplots(figsize=(2.4, 2.2))
    ax.imshow(a, cmap="Blues", vmin=0, vmax=a.max() * 1.2)
    for i in range(2):
        for j in range(2):
            ax.text(j, i, a[i, j], ha="center", va="center", fontsize=14,
                    color="white" if a[i, j] > a.max() / 2 else "black")
    ax.set_xticks([0, 1], labs); ax.set_yticks([0, 1], labs)
    ax.set_xlabel("Predicted"); ax.set_ylabel("Actual")
    fig.tight_layout(); fig.savefig(out); plt.close(fig)

def heat(csv_path, bin_s=5):
    bins = defaultdict(lambda: defaultdict(list)); tones = None; tmax = 0
    with open(csv_path, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            t = float(r["time_s"]); b = int(t // bin_s); tmax = max(tmax, t)
            sc = json.loads(r["scidx"]); ph = json.loads(r["phi_code"]); tones = sc
            for idx, code in zip(sc, ph):
                bins[b][idx].append(2 * math.pi * (code + .5) / 64)
    order = sorted(tones); nb = int(tmax // bin_s) + 1
    img = np.ones((len(order), nb, 3))
    for b in range(nb):
        for k, sc in enumerate(order):
            v = bins[b].get(sc)
            if v:
                h = (math.degrees(math.atan2(sum(map(math.sin, v)), sum(map(math.cos, v)))) % 360) / 360
                img[k, b] = hsv_to_rgb((h, .68, .85))
    return img, order, nb * bin_s

def heatmaps(d, out):
    fig, axs = plt.subplots(1, 2, figsize=(7.0, 2.3), sharey=True)
    for ax, name, title in zip(axs, ["day3-pair2-open", "day3-pair2-closed"], ["Door open", "Door closed"]):
        img, order, T = heat(d / f"{name}.csv")
        ax.imshow(img, aspect="auto", origin="lower", extent=[0, T, 0, len(order)], interpolation="nearest")
        ax.set_title(f"{title} (24 Nov, pair 2)"); ax.set_xlabel("Elapsed time (s)")
    axs[0].set_ylabel("VHT tone index (low to high)")
    fig.tight_layout(); fig.savefig(out); plt.close(fig)

def loso(res, out):
    f = res["folds"]; names = [x["test_session"].replace("day1-", "23N ").replace("day3-", "24N ") for x in f]
    acc = [100 * x["accuracy"] for x in f]
    fig, ax = plt.subplots(figsize=(3.3, 2.4))
    cols = ["#3667a8" if x["test_session"].startswith("day3") else "#999999" for x in f]
    ax.barh(range(len(f)), acc, color=cols); ax.set_yticks(range(len(f)), names, fontsize=6.5)
    ax.invert_yaxis(); ax.set_xlim(0, 100); ax.set_xlabel("Window accuracy (%)")
    ax.axvline(100 * res["mean_fold_accuracy"], color="k", ls="--", lw=.8)
    fig.tight_layout(); fig.savefig(out); plt.close(fig)

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--derived", type=Path, default=Path("data/derived"))
    ap.add_argument("--outdir", type=Path, default=Path("paper/arxiv/figures"))
    a = ap.parse_args(); a.outdir.mkdir(parents=True, exist_ok=True)
    confusion(json.load(open(a.derived / "final_day3_holdout.json")), a.outdir / "confusion_holdout.pdf")
    heatmaps(a.derived, a.outdir / "phi_heatmaps.pdf")
    loso(json.load(open(a.derived / "final_loso.json")), a.outdir / "loso_accuracy.pdf")
    print("figures written to", a.outdir)

if __name__ == "__main__":
    main()
