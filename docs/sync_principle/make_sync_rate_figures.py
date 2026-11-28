"""Clapperboard / starting pistol with different sampling rates. Timings are schematic;
the relative rates (8x, 4x, 2x, 1x) are drawn to scale."""
import numpy as np
from theme import BG as BG_
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Rectangle
from make_sync_figures import INK, RED, KEEP, clap_icon, pistol_icon, vline, save

NAMES = ["Force sensor", "Robot", "Motive", "Camera"]
MULT = [8, 4, 2, 1]
SLOW = 1.2                     # camera sample spacing, axis units
Y, H = [3, 2, 1, 0], 0.30
BG, PALE = "#e2e5ea", "#a9b6c6"


def base(ax, title):
    ax.set_xlim(-2.75, 10.4); ax.set_ylim(-2.1, 6.3)
    ax.set_aspect("equal"); ax.axis("off")
    ax.text(0.95, 5.2, title, fontsize=22, weight="bold", color=INK, va="center")
    for n, m, y in zip(NAMES, MULT, Y):
        ax.text(-0.2, y + .13, n, ha="right", va="center", color=INK)
        ax.text(-0.2, y - .24, f"{m}× rate", ha="right", va="center", color="#5d6470", fontsize=12.5)
    ax.annotate("", (10.2, -0.75), (0, -0.75), arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.3))
    ax.text(10.2, -1.15, "Time", ha="right", va="center", color=INK)


def ticks(ax, t, y, color, m):
    ax.vlines(t, y - H, y + H, color=color, lw=1.2 if m >= 4 else 2.2, zorder=2)


def legend(ax, handles):
    ax.legend(handles=handles, loc="center", bbox_to_anchor=(4.6, -1.75), bbox_transform=ax.transData,
              ncol=len(handles), frameon=False, fontsize=13, handletextpad=0.5, columnspacing=1.6)


def dot(ax, x, y):
    ax.plot(x, y, "o", ms=9, mfc=BG_, mec=RED, mew=2.2, zorder=7)


def clapper(ax):
    base(ax, "Clapperboard"); clap_icon(ax, -0.85, 4.55)
    c0, c1 = 2.6, 7.6
    spans = [(1.70, 8.2, .05), (0.90, 8.6, .05), (0.30, 9.4, .10), (2.10, 9.0, .10)]
    for (s, e, ph), m, y in zip(spans, MULT, Y):
        t = np.arange(s + ph, e + 1e-9, SLOW / m)
        ax.add_patch(Rectangle((s, y - H), e - s, 2 * H, fc=BG, ec="none"))
        keep = (t >= c0) & (t <= c1)
        ticks(ax, t[~keep], y, PALE, m); ticks(ax, t[keep], y, KEEP, m)
        dot(ax, t[keep][0], y)
    vline(ax, c0, "Clap"); vline(ax, c1, "End clap")
    ax.text(5.1, -1.2, "Keep", ha="center", va="center", color=KEEP, weight="bold")
    legend(ax, [Line2D([], [], color=KEEP, lw=2, label="sample"),
                Line2D([], [], marker="o", ls="", ms=9, mfc=BG_, mec=RED, mew=2.2,
                       label="first sample after the clap")])


def pistol(ax):
    base(ax, "Starting pistol"); pistol_icon(ax, -1.0, 4.75)
    s0, s1 = 1.2, 7.8
    for d, m, y in zip([0.5, 1.4, 0.8, 1.9], MULT, Y):
        a, b = s0 + d, s1 + d * 0.6
        ax.add_patch(Rectangle((a, y - H), b - a, 2 * H, fc=BG, ec="none"))
        t = np.arange(a, b + 1e-9, SLOW / m)
        ticks(ax, t, y, KEEP, m)
        ax.annotate("", (t[0] - .13, y), (s0, y),
                    arrowprops=dict(arrowstyle="-|>", color=RED, lw=1.5, shrinkA=0, shrinkB=0))
        dot(ax, t[0], y)
    vline(ax, s0, "Start signal"); vline(ax, s1, "Stop signal")
    legend(ax, [Line2D([], [], color=KEEP, lw=2, label="sample"),
                Line2D([], [], marker=">", color=RED, lw=1.5, ms=7, markevery=[1], label="delay"),
                Line2D([], [], marker="o", ls="", ms=9, mfc=BG_, mec=RED, mew=2.2, label="first sample")])


if __name__ == "__main__":
    for f, n in ((clapper, "sync_rates_clapperboard"), (pistol, "sync_rates_starting_pistol")):
        fig, ax = plt.subplots(figsize=(8.5, 5.4)); f(ax); save(fig, n)
    fig, axs = plt.subplots(1, 2, figsize=(17, 5.4))
    clapper(axs[0]); pistol(axs[1]); fig.subplots_adjust(wspace=0.04)
    save(fig, "sync_rates_comparison")
