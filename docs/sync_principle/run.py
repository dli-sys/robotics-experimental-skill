"""Draws ../figures/sync-principle.png and .svg. Needs: pip install matplotlib numpy fonttools brotli"""
import runpy
import tempfile
from pathlib import Path
import matplotlib.font_manager as fm
from fontTools.ttLib import TTFont

here = Path(__file__).parent
f = TTFont(here.parent / "fonts" / "schibsted-grotesk-latin-wght-normal.woff2")
f.flavor = None
ttf = Path(tempfile.mkdtemp()) / "SchibstedGrotesk.ttf"
f.save(ttf)
fm.fontManager.addfont(str(ttf))
runpy.run_path(str(here / "make_three_row_figure.py"), run_name="__main__")
