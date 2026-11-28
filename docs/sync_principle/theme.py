"""Theme for the sync schematics, in the palette of the README figures. One colour per role."""
import matplotlib as mpl

BG = "#161c1a"
SENSOR = ["#c6d3df", "#7fb4d6", "#d9a8c7", "#d8bb7a"]   # Sensor 1-4
MARKER = ["o", "s", "^", "D"]                           # second cue
SIGNAL = "#9fc7b8"                                      # start/stop signals, clap, latency only
CLOCK = "#5a6562"                                       # shared clock
INK, KEY = "#e3e2da", "#8e948d"


def tint(c, a):
    """Mix colour c with the background; a = share of c."""
    r, g, b = mpl.colors.to_rgb(c)
    return tuple((1 - a) * v0 + a * v for v0, v in zip(mpl.colors.to_rgb(BG), (r, g, b)))


def apply():
    mpl.rcParams.update({"font.family": ["Schibsted Grotesk", "DejaVu Sans"], "svg.fonttype": "none",
                         "mathtext.fontset": "dejavusans", "font.size": 14,
                         "text.color": INK, "legend.labelcolor": KEY})
