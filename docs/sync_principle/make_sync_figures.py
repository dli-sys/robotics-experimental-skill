from theme import BG as BG_
"""Static clapperboard / starting-pistol figures. Timings are schematic."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon

plt.rcParams.update({"font.size": 15, "svg.fonttype": "none"})
NAMES = ["Robot", "Force sensor", "Motive", "Camera"]
KEEP, CUT, INK, RED = "#7fb4d6", "#2c3a44", "#e3e2da", "#9fc7b8"
H = 0.56
Y = [3, 2, 1, 0]


def base(ax, title):
    ax.set_xlim(-2.75, 10.4)
    ax.set_ylim(-1.5, 6.3)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.text(0.95, 5.2, title, fontsize=22, weight="bold", color=INK, va="center")
    for n, y in zip(NAMES, Y):
        ax.text(-0.2, y, n, ha="right", va="center", color=INK)
    ax.annotate("", (10.2, -0.75), (0, -0.75),
                arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.3))
    ax.text(10.2, -1.15, "Time", ha="right", va="center", color=INK)


def bar(ax, x0, x1, y, c):
    ax.add_patch(Rectangle((x0, y - H / 2), x1 - x0, H, fc=c, ec="none"))


def vline(ax, x, label):
    ax.plot([x, x], [-0.75, 3.55], color=RED, lw=2.2, zorder=5)
    ax.text(x, 3.8, label, ha="center", va="center", color=RED, weight="bold")


def clap_icon(ax, x, y):
    ax.add_patch(Rectangle((x, y), 1.3, 0.75, fc=INK))
    ax.add_patch(Rectangle((x, y + 0.78), 1.3, 0.17, fc=BG_, ec=INK, lw=1))
    for k in range(3):
        a = x + 0.12 + 0.42 * k
        ax.add_patch(Polygon([(a, y + .78), (a + .18, y + .78), (a + .28, y + .95), (a + .1, y + .95)], fc=INK))
    ax.add_patch(Polygon([(x, y + 1.0), (x + 1.27, y + 1.32), (x + 1.23, y + 1.49), (x - .04, y + 1.17)],
                         fc=BG_, ec=INK, lw=1))
    for k in range(3):
        t = 0.12 + 0.3 * k
        a, b = x + 1.27 * t, y + 1.0 + 0.32 * t
        ax.add_patch(Polygon([(a, b), (a + .18, b + .045), (a + .2, b + .22), (a + .02, b + .175)], fc=INK))


def pistol_icon(ax, x, y):
    ax.add_patch(Polygon([(x, y + .95), (x + .12, y + .62), (x + .02, y), (x + .42, y), (x + .52, y + .52),
                          (x + .85, y + .55), (x + .85, y + .68), (x + 1.25, y + .68), (x + 1.25, y + .95)], fc=INK))
    ax.plot([x + .53, x + .58, x + .78, x + .82], [y + .5, y + .3, y + .3, y + .5], color=INK, lw=2)
    for dx, dy in [(.25, 0), (.2, .18), (.2, -.18)]:
        ax.plot([x + 1.34, x + 1.34 + dx], [y + .82 + dy * .4, y + .82 + dy], color=RED, lw=2.2)


def clapper(ax):
    base(ax, "Clapperboard")
    clap_icon(ax, -0.85, 4.55)
    c0, c1 = 2.6, 7.6
    for (s, e), y in zip([(0.9, 8.6), (1.7, 8.2), (0.3, 9.4), (2.1, 9.0)], Y):
        bar(ax, s, e, y, CUT)
        bar(ax, c0, c1, y, KEEP)
    vline(ax, c0, "Clap")
    vline(ax, c1, "End clap")
    ax.text(5.1, -1.2, "Keep", ha="center", va="center", color=KEEP, weight="bold")


def pistol(ax):
    base(ax, "Starting pistol")
    pistol_icon(ax, -1.0, 4.75)
    s0, s1 = 1.2, 7.8
    for k, (d, y) in enumerate(zip([0.5, 1.4, 0.8, 1.9], Y), 1):
        bar(ax, s0 + d, s1 + d * 0.6, y, KEEP)
        ax.annotate("", (s0 + d + .03, y), (s0, y),
                    arrowprops=dict(arrowstyle="-|>", color=RED, lw=1.5, shrinkA=0, shrinkB=0))
        ax.text(s0 + d + 0.15, y, f"delay {k}", ha="left", va="center", color=BG_, fontsize=13)
    vline(ax, s0, "Start signal")
    vline(ax, s1, "Stop signal")


def save(fig, name):
    for ext in ("png", "svg"):
        fig.savefig(f"{name}.{ext}", dpi=300, bbox_inches="tight", facecolor=BG_)
    plt.close(fig)


if __name__ == "__main__":
    for f, n in ((clapper, "sync_clapperboard"), (pistol, "sync_starting_pistol")):
        fig, ax = plt.subplots(figsize=(8.5, 5))
        f(ax)
        save(fig, n)
    fig, axs = plt.subplots(1, 2, figsize=(17, 5))
    clapper(axs[0]); pistol(axs[1])
    fig.subplots_adjust(wspace=0.04)
    save(fig, "sync_comparison")
