"""Architecture diagram with the main contributions beside it (python docs/make_architecture.py).
Writes docs/figures/architecture.png and .pdf. Badges 1-3 tie each contribution to its blocks."""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.patches import Circle, FancyBboxPatch, Rectangle

TEXT, SUB, EDGE, WIRE, LABEL = "#222222", "#6b6b6b", "#cdcdc6", "#a3a3a3", "#6b6b6b"
HI_FILL, HI_EDGE, BLUE = "#eef4fd", "#4a7bd0", "#4a7bd0"
OUT = Path(__file__).resolve().parent / "figures" / "architecture"

plt.rcParams["font.family"] = "DejaVu Sans"
fig = plt.figure(figsize=(16.5, 5.8), dpi=200)
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, 165)
ax.set_ylim(0, 58)
ax.axis("off")


def box(x, y, w, h, title, sub=None, size=10.5, fill="white", edge=EDGE, lw=1.1, weight="normal", r=0.9):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0,rounding_size={r}", fc=fill, ec=edge, lw=lw,
                                zorder=2))
    ty = y + h / 2 + (1.25 if sub else 0)
    ax.text(x + w / 2, ty, title, ha="center", va="center", fontsize=size, color=TEXT, weight=weight, zorder=3)
    if sub:
        ax.text(x + w / 2, y + h / 2 - 1.7, sub, ha="center", va="center", fontsize=8, color=SUB, zorder=3)


def wire(pts, dotted=False, color=WIRE):
    xs, ys = zip(*pts)
    ax.plot(xs, ys, color=color, lw=1.1, ls=(0, (1.2, 1.8)) if dotted else "-", zorder=1)
    (x0, y0), (x1, y1) = pts[-2], pts[-1]
    back = (x1 - 0.8 * (x1 > x0) + 0.8 * (x1 < x0), y1 - 0.8 * (y1 > y0) + 0.8 * (y1 < y0))
    ax.annotate("", xy=pts[-1], xytext=back, zorder=4,
                arrowprops=dict(arrowstyle="-|>", color=color, lw=1.1, mutation_scale=10, shrinkA=0, shrinkB=0))


def badge(x, y, n, r=1.05, size=7.5):
    ax.add_patch(Circle((x, y), r, fc=BLUE, ec="white", lw=1.0, zorder=6))
    ax.text(x, y - 0.05, str(n), ha="center", va="center", fontsize=size, color="white", weight="bold", zorder=7)


# --- input ---
box(6, 33, 21, 7.5, "Sensor data", "IMU + GPS fixes")
wire([(16.5, 40.5), (16.5, 51), (41.6, 51)])

# --- the pipeline ---
X, W = 42, 48
CX = X + W / 2
box(X, 47.5, W, 7, "Data processing", "time sync · degraded sections · train / test split", size=11.5)
wire([(CX, 47.5), (CX, 45.6)])
box(X + 6, 42.4, W - 12, 3.0, "Initial setting THETA0  ·  from IMU still window and GPS noise", size=8, r=0.6)
wire([(CX, 42.4), (CX, 40.9)])
box(X + 3, 37.7, W - 6, 3.0, "Tuners:  GWO  ·  BO  ·  LLM", size=8.8, weight="bold", r=0.6)
badge(X + 3, 40.7, 3)
wire([(CX, 37.7), (CX, 35.4)])

# the condition-aware EKF (the core: highlighted)
ax.add_patch(FancyBboxPatch((X, 14), W, 21.2, boxstyle="round,pad=0,rounding_size=1.1", fc=HI_FILL, ec=HI_EDGE,
                            lw=1.6, zorder=2))
ax.text(CX, 32.6, "Condition-aware EKF", ha="center", va="center", fontsize=13, weight="bold", color=TEXT, zorder=3)
box(X + 8, 26.6, W - 16, 3.2, "Condition detector  ·  noise from the fixes", size=8.4, r=0.6)
badge(X + 8, 29.8, 1)
wire([(CX, 26.6), (CX, 25.3)])
# the library as a range of GPS conditions
bx0, bx1, by0, by1 = X + 9, X + W - 9, 22.0, 23.6
ax.text(CX, 24.6, "Q/R library  ·  one entry per noise level", ha="center", va="center", fontsize=8.4,
        color=TEXT, zorder=3)
cmap = LinearSegmentedColormap.from_list("cond", ["#dbe7fb", "#4a7bd0"])
ax.imshow(np.linspace(0, 1, 256)[None, :], extent=(bx0, bx1, by0, by1), aspect="auto", cmap=cmap, zorder=3)
ax.add_patch(Rectangle((bx0, by0), bx1 - bx0, by1 - by0, fc="none", ec=HI_EDGE, lw=0.8, zorder=4))
for f in np.linspace(0, 1, 5)[1:-1]:
    x = bx0 + f * (bx1 - bx0)
    ax.plot([x, x], [by0, by1], color="white", lw=1.0, zorder=4)
ax.text(bx0, by0 - 1.2, "nominal", ha="left", va="center", fontsize=7.6, color=SUB, zorder=3)
ax.text(bx1, by0 - 1.2, "extreme", ha="right", va="center", fontsize=7.6, color=SUB, zorder=3)
badge(bx0, by1, 1)
wire([(CX, 20.4), (CX, 19.5)])
box(X + 8, 16.3, W - 16, 3.2, "EKF update  ·  jump and drift checks on each fix", size=8.4, r=0.6)
badge(X + 8, 19.5, 2)

# online update: a new condition gets its own entry while driving
box(99, 21.6, 15, 6.8, "Online update", "instant R, then search", size=9)
ax.plot([X + W - 8, 99], [27.6, 27.6], color=WIRE, lw=1.1, zorder=5)
ax.annotate("", xy=(99, 27.6), xytext=(98.2, 27.6), zorder=5,
            arrowprops=dict(arrowstyle="-|>", color=WIRE, lw=1.1, mutation_scale=10, shrinkA=0, shrinkB=0))
ax.text(90.8, 28.6, "new condition", ha="left", va="center", fontsize=7.6, color=LABEL)
ax.plot([99, bx1 + 0.2], [22.8, 22.8], color=WIRE, lw=1.1, zorder=5)
ax.annotate("", xy=(bx1 + 0.2, 22.8), xytext=(bx1 + 1.0, 22.8), zorder=5,
            arrowprops=dict(arrowstyle="-|>", color=WIRE, lw=1.1, mutation_scale=10, shrinkA=0, shrinkB=0))
ax.text(90.8, 21.7, "new entry", ha="left", va="center", fontsize=7.6, color=LABEL)

# --- the score and the feedback loop (no ground truth) ---
wire([(CX, 14), (CX, 11.9)])
box(X, 4, W, 7.6, "GPS-only score  J", "innovation with simulated dropouts  ·  pick closest to THETA0", size=11.5)
badge(X, 11.6, 2)
wire([(X + W, 7.8), (118, 7.8), (118, 39.2), (X + W - 2.7, 39.2)], dotted=True, color=BLUE)
ax.text(119.3, 23.5, "no ground truth", rotation=90, ha="left", va="center", fontsize=8.2, color=BLUE,
        style="italic")

# --- contributions ---
CXT = 128
ax.text(CXT, 50, "Contributions", ha="left", va="center", fontsize=15, weight="bold", color=TEXT)
items = [("Condition-aware Q/R library", "One setting per GPS condition, switched\nand extended while driving."),
         ("No ground truth needed", "A GPS-only score replaces the reference\ntrajectory. Each fix is checked too."),
         ("Works with different tuners", "GWO, BO and an LLM, compared at\nthe same search budget.")]
for k, (head, body) in enumerate(items):
    y = 42.5 - k * 11.5
    badge(CXT + 1.2, y, k + 1, r=1.35, size=9)
    ax.text(CXT + 4, y, head, fontsize=10.6, weight="bold", color=TEXT, va="center")
    ax.text(CXT + 4, y - 2.1, body, fontsize=8.8, color=SUB, va="top", linespacing=1.4)

OUT.parent.mkdir(parents=True, exist_ok=True)
for ext in ("png", "pdf"):
    fig.savefig(OUT.with_suffix("." + ext), facecolor="white")
print(f"wrote {OUT}.png and .pdf")
