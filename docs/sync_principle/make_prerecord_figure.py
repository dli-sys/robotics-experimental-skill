"""SCHEMATIC, not data. Panel 5: sensors stream first, actuator starts later.
Ends are enlarged and the middle is omitted."""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.gridspec import GridSpec
from matplotlib.lines import Line2D
from matplotlib.patches import Patch, Rectangle
import make_three_row_figure as m3
from theme import SENSOR, SIGNAL, INK, KEY, tint, BG as BG_

XMAX, H, MULT = 23.9, .30, [8, 4, 2, 1]
S0, LAT, CMD, DA, OFF, DB, END = 1.0, [.5, 1.4, .8, 1.9], 8.0, 1.0, 16.4, .8, 20.6
RUN0, RUN1, GAP = CMD + DA, OFF + DB, (11.55, 13.25)
ACT, TOP = "#5d6470", 5.85
Y = [4, 3, 2, 1]
LO = S0 + max(LAT)


def line(ax, x, s):
    ax.plot([x, x], [-.75, 4.55], color=SIGNAL, lw=2.2, zorder=5)
    ax.text(x, 4.8, s, ha="center", va="center", color=SIGNAL, weight="bold")


def arrow(ax, x0, x1, y, tip=.13):
    ax.annotate("", (x1 - tip, y), (x0, y),
                arrowprops=dict(arrowstyle="-|>", color=SIGNAL, lw=1.5, shrinkA=0, shrinkB=0), zorder=6)


def span(ax, a, b, s, bold=False):
    ax.annotate("", (b, -1.05), (a, -1.05), arrowprops=dict(arrowstyle="<|-|>", color=INK, lw=1.2, shrinkA=0, shrinkB=0))
    ax.text((a + b) / 2, -1.45, s, ha="center", va="center", color=INK, weight="bold" if bold else "normal")


def prerecord(ax):
    ax.set_xlim(-2.75, XMAX + .2); ax.set_ylim(-2.75, 6.4); ax.set_aspect("equal"); ax.axis("off")
    ax.text(0, TOP, "5.1  Primed: sensors first, actuator later", fontsize=22, weight="bold", color=INK, va="center")
    for k, (m, y, d) in enumerate(zip(MULT, Y, LAT)):
        c, a, b = SENSOR[k], S0 + d, END + d * .6
        t = np.arange(a, b + 1e-9, 1.6 / m)
        keep = (t >= LO - 1e-9) & (t <= END)
        ax.text(-.2, y + .13, f"Sensor {k+1}", ha="right", va="center", color=INK)
        ax.text(-.2, y - .24, f"{m}× rate", ha="right", va="center", color=KEY, fontsize=12.5)
        ax.add_patch(Rectangle((a, y - H), b - a, 2 * H, fc=tint(c, .10), ec="none", zorder=0))
        lw = 1.4 if m >= 4 else 2.4
        ax.vlines(t[~keep], y - H, y + H, color=tint(c, .42), lw=lw, zorder=3)
        ax.vlines(t[keep], y - H, y + H, color=c, lw=lw, zorder=3)
        arrow(ax, S0, a, y); m3.dot(ax, a, y); m3.dt(ax, S0 - .42, y, k + 1)
    ax.text(-.2, 0, "Actuator", ha="right", va="center", color=INK)
    ax.add_patch(Rectangle((RUN0, -H), RUN1 - RUN0, 2 * H, fc=tint(ACT, .55), ec=ACT, hatch="///", lw=1.2, zorder=3))
    arrow(ax, CMD, RUN0, 0); m3.dot(ax, RUN0, 0)
    arrow(ax, OFF, RUN1, 0, 0)
    ax.text(CMD + .42, .28, r"$\Delta t_A$", ha="center", va="center", color=SIGNAL, fontsize=13, zorder=7)
    ax.annotate("", (XMAX, -.75), (0, -.75), arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.3))
    ax.text(XMAX, -1.15, "Time", ha="right", va="center", color=INK)
    line(ax, S0, "Start sensors"); line(ax, LO + .0, ""); line(ax, CMD, "Start actuator")
    ax.text(LO + .15, 4.8, "All streaming", ha="left", va="center", color=SIGNAL, weight="bold")
    line(ax, OFF, "Stop actuator"); line(ax, END, "Stop sensors")
    ax.add_patch(Rectangle((GAP[0], -.95), GAP[1] - GAP[0], 5.45, fc=BG_, ec="none", zorder=8))
    for y in Y + [0]:
        ax.text(np.mean(GAP), y, "···", ha="center", va="center", color=INK, fontsize=22, weight="bold", zorder=9)
    for x in GAP:
        ax.plot([x - .1, x + .1], [-.95, -.55], color=INK, lw=1.5, zorder=9)
    span(ax, LO, RUN0, "Pre-record (enlarged)"); span(ax, RUN0, RUN1, "Actuator run", True); span(ax, RUN1, END, "Post-record (enlarged)")
    ax.legend(handles=[m3.L_SAMPLE, m3.L_LAT, m3.l_clap("first signal / actuator really starts"),
                       Patch(fc=tint(ACT, .55), ec=ACT, hatch="///", label="actuator running")],
              loc="center", bbox_to_anchor=(XMAX / 2, -2.3), bbox_transform=ax.transData, ncol=4,
              frameon=False, fontsize=13, columnspacing=1.6)


def easy(ax):
    """One start signal for everything; the actuator is treated as channel 5."""
    da, stop, db = 1.1, 18.4, .8
    run0, run1 = S0 + da, stop + db
    ax.set_xlim(-2.75, XMAX + .2); ax.set_ylim(-2.75, 6.4); ax.set_aspect("equal"); ax.axis("off")
    ax.text(0, TOP, "5.2  Easy: everything starts together, actuator = channel 5", fontsize=22,
            weight="bold", color=INK, va="center")
    for k, (m, y, d) in enumerate(zip(MULT, Y, LAT)):
        c, a, b = SENSOR[k], S0 + d, stop + d * .6
        t = np.arange(a, b + 1e-9, 1.6 / m)
        keep = (t >= LO - 1e-9) & (t <= stop)
        ax.text(-.2, y + .13, f"Sensor {k+1}", ha="right", va="center", color=INK)
        ax.text(-.2, y - .24, f"{m}× rate", ha="right", va="center", color=KEY, fontsize=12.5)
        ax.add_patch(Rectangle((a, y - H), b - a, 2 * H, fc=tint(c, .10), ec="none", zorder=0))
        lw = 1.4 if m >= 4 else 2.4
        ax.vlines(t[~keep], y - H, y + H, color=tint(c, .42), lw=lw, zorder=3)
        ax.vlines(t[keep], y - H, y + H, color=c, lw=lw, zorder=3)
        arrow(ax, S0, a, y); m3.dot(ax, a, y); m3.dt(ax, S0 - .42, y, k + 1)
    ax.text(-.2, .13, "Actuator", ha="right", va="center", color=INK)
    ax.text(-.2, -.24, "channel 5", ha="right", va="center", color=KEY, fontsize=12.5)
    ax.add_patch(Rectangle((run0, -H), run1 - run0, 2 * H, fc=tint(ACT, .55), ec=ACT, hatch="///", lw=1.2, zorder=3))
    arrow(ax, S0, run0, 0); m3.dot(ax, run0, 0); m3.dt(ax, S0 - .42, 0, 5)
    arrow(ax, stop, run1, 0, 0)
    ax.annotate("", (XMAX, -.75), (0, -.75), arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.3))
    ax.text(XMAX, -1.15, "Time", ha="right", va="center", color=INK)
    line(ax, S0, "Start all"); line(ax, LO, ""); line(ax, stop, "Stop all")
    ax.text(LO + .15, 4.8, "All running", ha="left", va="center", color=SIGNAL, weight="bold")
    ax.add_patch(Rectangle((GAP[0], -.95), GAP[1] - GAP[0], 5.45, fc=BG_, ec="none", zorder=8))
    for y in Y + [0]:
        ax.text(np.mean(GAP), y, "···", ha="center", va="center", color=INK, fontsize=22, weight="bold", zorder=9)
    for x in GAP:
        ax.plot([x - .1, x + .1], [-.95, -.55], color=INK, lw=1.5, zorder=9)
    span(ax, LO, stop, "Keep", True)
    ax.annotate("", (LO, -1.05), (run0, -1.05), arrowprops=dict(arrowstyle="<|-|>", color=INK, lw=1.2,
                mutation_scale=9, shrinkA=0, shrinkB=0))
    ax.text((run0 + LO) / 2 - .2, -1.45, "run start not in all sensors", ha="center", va="center", color=INK, fontsize=13)
    ax.legend(handles=[m3.L_SAMPLE, m3.L_LAT, m3.l_clap("first signal / actuator really starts"),
                       Patch(fc=tint(ACT, .55), ec=ACT, hatch="///", label="actuator running")],
              loc="center", bbox_to_anchor=(XMAX / 2, -2.3), bbox_transform=ax.transData, ncol=4,
              frameon=False, fontsize=13, columnspacing=1.6)


if __name__ == "__main__":
    fig = plt.figure(figsize=(17, 27))
    gs = GridSpec(5, 2, height_ratios=[8.8, 7.6, 7.6, 9.15, 9.15], wspace=.03, hspace=.03,
                  left=.01, right=.99, top=.99, bottom=.01)
    m3.clapper(fig.add_subplot(gs[0, 0]))
    m3.pistol(fig.add_subplot(gs[0, 1]))
    m3.combined(fig.add_subplot(gs[1, :]))
    m3.resample(fig.add_subplot(gs[2, :]))
    prerecord(fig.add_subplot(gs[3, :]))
    easy(fig.add_subplot(gs[4, :]))
    m3.save(fig, "sync-principle")
