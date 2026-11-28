"""Theme for the sync schematics, in the palette of the README figures. One colour per role."""
import matplotlib as mpl

BG = "#eef0f3"
SENSOR = ["#39424e", "#1A86A0", "#A8568F", "#B77F00"]   # Sensor 1-4
MARKER = ["o", "s", "^", "D"]                           # second cue
SIGNAL = "#1f2de6"                                      # start/stop signals, clap, latency only
CLOCK = "#8a909a"                                       # shared clock
INK, KEY = "#0b0c0e", "#5d6470"


def tint(c, a):
    """Mix colour c with the background; a = share of c."""
    r, g, b = mpl.colors.to_rgb(c)
    return tuple((1 - a) * v0 + a * v for v0, v in zip(mpl.colors.to_rgb(BG), (r, g, b)))


def apply():
    mpl.rcParams.update({"font.family": ["Schibsted Grotesk", "DejaVu Sans"], "svg.fonttype": "none",
                         "mathtext.fontset": "dejavusans", "font.size": 14,
                         "text.color": INK, "legend.labelcolor": KEY})
