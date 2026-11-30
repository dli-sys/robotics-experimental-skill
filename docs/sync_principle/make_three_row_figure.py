"""SCHEMATIC, not data. Three rows: [1 clapperboard, 2 starting pistol]; 3 combined,
remove delay; 4 resample. Combined = one start signal; each sensor's first signal after
it is its clap, and latency = first signal - start signal, read on one logging clock.
Rows 2-3 use the same streams as panel 2. The start and end are enlarged and the middle
is omitted, so latencies look much longer than they are in a whole trial."""
import numpy as np
from theme import BG as BG_
import matplotlib.pyplot as plt
from matplotlib.gridspec import GridSpec
from matplotlib.lines import Line2D
from matplotlib.patches import Rectangle
import make_sync_rate_figures as before
from make_sync_figures import clap_icon, pistol_icon, vline
from make_sync_rate_figures import MULT, SLOW, Y, H, base, dot
from theme import SENSOR, MARKER, SIGNAL, CLOCK, INK, KEY, tint, apply

apply()
NAMES = before.NAMES = ["Sensor 1", "Sensor 2", "Sensor 3", "Sensor 4"]
K, XMAX = 2.55, 23.9                          # time stretch, right edge
CUSTOM = 3                                    # custom target, in multiples of the slowest rate
S0, S1, LAT = 1.2, 7.8, [0.5, 1.4, 0.8, 1.9]
T = [np.arange(S0 + d, S1 + d * .6 + 1e-9, SLOW / m) for d, m in zip(LAT, MULT)]
LO, HI = max(t[0] for t in T), S1             # last first-signal -> stop signal


def save(fig, name):
    for ext in ("png", "svg"):
        fig.savefig(str(__import__("pathlib").Path(__file__).resolve().parent.parent / "figures" / f"{name}.{ext}"), dpi=150, bbox_inches="tight", facecolor=BG_)
    plt.close(fig)


def row(ax, k, t, keep=None, span=None):
    """One sensor row: tinted band plus sample ticks, pale where not kept."""
    c, m, y = SENSOR[k], MULT[k], Y[k]
    a, b = span if span else (t[0], t[-1])
    ax.add_patch(Rectangle((a, y - H), b - a, 2 * H, fc=tint(c, .10), ec="none", zorder=0))
    keep = np.ones_like(t, bool) if keep is None else keep
    lw = 1.4 if m >= 4 else 2.4
    ax.vlines(t[~keep], y - H, y + H, color=tint(c, .42), lw=lw, zorder=3)
    ax.vlines(t[keep], y - H, y + H, color=c, lw=lw, zorder=3)


def lat_arrow(ax, x0, x1, y):
    ax.annotate("", (x1 - .13, y), (x0, y),
                arrowprops=dict(arrowstyle="-|>", color=SIGNAL, lw=1.5, shrinkA=0, shrinkB=0), zorder=6)
    dot(ax, x1, y)


def dt(ax, x, y, k):
    ax.text(x, y, rf"$\Delta t_{k}$", ha="center", va="center", color=SIGNAL, fontsize=13, zorder=7)


def keep_label(ax, x):
    ax.text(x, -1.2, "Keep", ha="center", va="center", color=INK, weight="bold")


def omit(ax, g0, g1, start_x, end_x):
    """Blank the middle of every row and the axis, and label both ends as enlarged."""
    ax.add_patch(Rectangle((g0, -.95), g1 - g0, 4.45, fc=BG_, ec="none", zorder=8))
    for y in Y:
        ax.text((g0 + g1) / 2, y, "···", ha="center", va="center", color=INK, fontsize=22,
                weight="bold", zorder=9)
    for x in (g0, g1):
        ax.plot([x - .1, x + .1], [-.95, -.55], color=INK, lw=1.5, zorder=9)
    ax.text(end_x, -1.2, "end (enlarged)", ha="center", va="center", color=KEY, fontsize=13, style="italic")
    if np.isscalar(start_x):
        ax.text(start_x, -1.2, "start (enlarged)", ha="center", va="center", color=KEY,
                fontsize=13, style="italic")
    else:
        ax.annotate("", (start_x[1], -1.0), (start_x[0], -1.0),
                    arrowprops=dict(arrowstyle="<|-|>", color=SIGNAL, lw=1.3, shrinkA=0, shrinkB=0))
        ax.text(np.mean(start_x), -1.36, "latency (enlarged)", ha="center", va="center", color=SIGNAL,
                fontsize=13, style="italic")


# legend keys: grey stands for "any sensor"
L_SAMPLE = Line2D([], [], color=KEY, lw=2, label="sample")
L_RAW = Line2D([], [], color=tint(KEY, .42), lw=2, label="raw sample")
L_LAT = Line2D([], [], marker=">", color=SIGNAL, lw=1.5, ms=7, markevery=[1], label=r"latency $\Delta t$")
L_CLOCK = Line2D([], [], color=CLOCK, lw=1.2, ls=(0, (4, 2)), label="shared clock")


def l_clap(label):
    return Line2D([], [], marker="o", ls="", ms=9, mfc=BG_, mec=SIGNAL, mew=2.2, label=label)


def l_dot(label, filled):
    return Line2D([], [], marker="o", ls="", ms=8, mfc=KEY if filled else BG_, mec=KEY, mew=1.8, label=label)


def legend(ax, handles, x=XMAX / 2, y=-2.1):
    ax.legend(handles=handles, loc="center", bbox_to_anchor=(x, y), bbox_transform=ax.transData,
              ncol=len(handles), frameon=False, fontsize=13, handletextpad=.5, columnspacing=1.6)


def clapper(ax):
    base(ax, "1  Clapperboard")
    clap_icon(ax, -0.85, 4.55)
    c0, c1 = 2.6, 7.6
    spans = [(1.70, 8.2, .05), (0.90, 8.6, .05), (0.30, 9.4, .10), (2.10, 9.0, .10)]
    for k, (s, e, ph) in enumerate(spans):
        t = np.arange(s + ph, e + 1e-9, SLOW / MULT[k])
        keep = (t >= c0) & (t <= c1)
        row(ax, k, t, keep, (s, e))
        dot(ax, t[keep][0], Y[k])
    vline(ax, c0, "Clap")
    vline(ax, c1, "End clap")
    keep_label(ax, 5.1)
    omit(ax, 4.50, 5.70, 2.3, 7.55)
    ax.set_ylim(-2.5, 6.3)
    legend(ax, [L_SAMPLE, l_clap("first sample after the clap")], 4.6, -2.15)


def pistol(ax):
    base(ax, "2  Starting pistol")
    pistol_icon(ax, -1.0, 4.75)
    for k, (t, d) in enumerate(zip(T, LAT)):
        row(ax, k, t, span=(t[0], S1 + d * .6))
        lat_arrow(ax, S0, t[0], Y[k])
        dt(ax, S0 - .42, Y[k], k + 1)
    vline(ax, S0, "Start signal")
    vline(ax, S1, "Stop signal")
    omit(ax, 4.75, 5.85, (S0, LO), 7.55)
    ax.set_ylim(-2.5, 6.3)
    legend(ax, [L_SAMPLE, L_LAT, l_clap("first sample")], 4.6, -2.15)


def wide(ax, title):
    ax.set_xlim(-2.75, XMAX + .2)
    ax.set_ylim(-2.4, 5.2)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.text(0, 4.75, title, fontsize=22, weight="bold", color=INK, va="center")
    for n, m, y in zip(NAMES, MULT, Y):
        ax.text(-.2, y + .13, n, ha="right", va="center", color=INK)
        ax.text(-.2, y - .24, f"{m}× rate", ha="right", va="center", color=KEY, fontsize=12.5)
    ax.annotate("", (XMAX, -.75), (0, -.75), arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.3))
    ax.text(XMAX, -1.15, "Time", ha="right", va="center", color=INK)
    for x, s in ((S0, "Start signal"), (LO, "All running"), (HI, "Stop signal")):
        vline(ax, x * K, s)
    for k, t in enumerate(T):
        x = t[0] * K
        lat_arrow(ax, S0 * K, x, Y[k])
        dt(ax, (S0 * K + x) / 2 - .06, Y[k] + .22, k + 1)
    keep_label(ax, (LO + HI) / 2 * K)
    omit(ax, 4.79 * K, 6.11 * K, (S0 * K, LO * K), 7.4 * K)


def combined(ax):
    wide(ax, "3  Combine 1 + 2, remove delay")
    for k, t in enumerate(T):
        row(ax, k, t * K, (t >= LO - 1e-9) & (t <= HI))
    legend(ax, [L_SAMPLE, L_LAT, l_clap("clap = first signal after start")])


def resample(ax, custom=None):
    """Resample to the highest rate (Sensor 1 timestamps), or to a custom multiple."""
    if custom is None:
        wide(ax, "4  Resample to the highest rate")
        g, rate = T[0][(T[0] >= LO) & (T[0] <= HI)], max(MULT)
    else:
        wide(ax, f"4  Resample to a custom rate (here {custom}×)")
        g, rate = np.arange(LO, HI + 1e-9, SLOW / custom), custom
    ax.vlines(g * K, -.75, 3.45, color=CLOCK, lw=.9, ls=(0, (4, 2)), zorder=0)
    for k, t in enumerate(T):
        assert t[0] <= g[0] + 1e-9 and t[-1] >= g[-1]   # no extrapolation
        c, m, y = SENSOR[k], MULT[k], Y[k]
        raw = t[(t >= LO - 1e-9) & (t <= HI)] * K
        ax.vlines(raw, y - H, y + H, color=tint(c, .42), lw=1.2 if m >= 4 else 2.6, zorder=3)
        ax.plot(g * K, np.full_like(g, y), ls="", marker=MARKER[k], ms=8 if k != 3 else 7,
                mec=c, mew=1.8, zorder=6, mfc=BG_ if m < rate else c)
    legend(ax, [L_LAT, l_clap("clap"), L_RAW, L_CLOCK,
                l_dot("kept" if custom is None else "down-sampled", True), l_dot("interpolated", False)])


def resample_custom(ax):
    resample(ax, CUSTOM)


if __name__ == "__main__":
    # needs matplotlib and numpy; the font is registered from ../fonts by run.py
    fig = plt.figure(figsize=(17, 15.2))
    gs = GridSpec(3, 2, height_ratios=[8.8, 7.6, 7.6], wspace=.03, hspace=.03,
                  left=.01, right=.99, top=.99, bottom=.01)
    clapper(fig.add_subplot(gs[0, 0]))
    pistol(fig.add_subplot(gs[0, 1]))
    combined(fig.add_subplot(gs[1, :]))
    resample(fig.add_subplot(gs[2, :]))
    save(fig, "sync-principle")
