"""README illustrations as SVG. All are schematics, not data.
Run: python make_readme_figures.py   then render the SVGs to PNG (see render() below)."""
import os
import subprocess
from pathlib import Path

OUT = Path(__file__).parent / "figures"
OUT.mkdir(exist_ok=True)
# Palette of the landing page (docs/index.html): cool grey ground, near-black ink, cobalt accent.
BG, INK, MID, LINE, SOFT, RED = "#eef0f3", "#0b0c0e", "#5d6470", "#b4bac4", "#e2e5ea", "#1f2de6"
SURF, DARK = "#ffffff", "#eef0f3"                         # card fill; text on a light (INK) box
S = ["#39424e", "#1A86A0", "#A8568F", "#B77F00"]          # sensor tracks only

FONT = ("<style>@font-face{font-family:'Schibsted Grotesk';font-weight:400 900;"
        "src:url(../fonts/schibsted-grotesk-latin-wght-normal.woff2) format('woff2')}</style>")


def T(x, y, s, size=20, w=400, c=INK, a="start"):
    s = s.replace("&", "&amp;").replace("<", "&lt;")
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{w}" fill="{c}" text-anchor="{a}">{s}</text>'


def R(x, y, w, h, f="none", st="none", sw=2, r=0, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" stroke="{st}" stroke-width="{sw}" {extra}/>'


def L(x1, y1, x2, y2, c=INK, sw=2.5, dash="", head=False):
    d = f'stroke-dasharray="{dash}"' if dash else ""
    h = f'marker-end="url(#{"r" if c == RED else "k"})"' if head else ""
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{sw}" stroke-linecap="round" {d} {h}/>'


def P(d, c=INK, sw=2.5, f="none", head=False):
    h = f'marker-end="url(#{"r" if c == RED else "k"})"' if head else ""
    return f'<path d="{d}" fill="{f}" stroke="{c}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" {h}/>'


def C(x, y, r, f="none", st=INK, sw=2.5):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="{st}" stroke-width="{sw}"/>'


def page(name, w, h, body, title):
    m = "".join(f'<marker id="{i}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
                f'<path d="M0 0L10 5L0 10z" fill="{c}"/></marker>' for i, c in (("k", INK), ("r", RED)))
    (OUT / f"{name}.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" '
        f'font-family="Schibsted Grotesk, Arial, Helvetica, sans-serif"><title>{title}</title><defs>{FONT}{m}</defs>'
        f'{R(0, 0, w, h, BG)}{"".join(body)}</svg>', encoding="utf-8")
    return name, w, h


def camera(x, y, flip=1):
    """Small camera on a tripod; x, y = lens centre."""
    b = [P(f"M{x - 34 * flip} {y + 24}L{x - 60 * flip} {y + 128}M{x - 34 * flip} {y + 24}L{x - 8 * flip} {y + 128}M{x - 34 * flip} {y + 24}V{y + 120}")]
    b += [R(min(x, x - 68 * flip), y - 24, 68, 48, SURF, INK, 2.5, 5), C(x, y, 16, SURF), C(x, y, 7, INK),
          R(x - (46 * flip) - 10, y - 36, 20, 12, SURF, INK, 2.5, 2)]
    return b


def tracks(x, y, w, starts, dy=30, h=18, steps=(7, 14, 28, 56)):
    b = []
    for k, (s, st) in enumerate(zip(starts, steps)):
        yy = y + k * dy
        b.append(R(x + s, yy, w - s, h, S[k], extra='fill-opacity=".16"'))
        t = x + s
        while t <= x + w:
            b.append(L(round(t, 1), yy, round(t, 1), yy + h, S[k], 2))
            t += st
    return b


def hero():
    b = [T(70, 118, "Robotics experiment", 58, 700), T(70, 168, "Say what you are curious about.", 27, 400, MID),
         T(70, 204, "It helps you test it, record it and check it.", 27, 400, MID)]
    # conversation
    b += [R(70, 252, 420, 62, SURF, INK, 2.5, 8), T(92, 291, "i want to test my soft gripper", 23)]
    b += [R(110, 334, 420, 92, INK, INK, 2.5, 8), T(132, 371, "What would you like to know about it,", 21, 400, DARK),
          T(132, 403, "and what do you expect to see?", 21, 400, DARK)]
    # setup
    b += [L(640, 426, 1210, 426, INK, 4)] + camera(760, 290)
    b += [P("M786 282L868 258M786 298L868 336", LINE, 2)]
    b += [R(880, 384, 130, 42, SURF, INK, 2.5, 3), T(945, 412, "force", 18, 400, MID, "middle")]     # load cell
    b += [R(905, 360, 80, 24, SOFT, INK, 2.5, 10)]                                                  # soft object
    b += [P("M945 210V300"), P("M945 300C915 306 905 330 912 356M945 300C975 306 985 330 978 356"), R(923, 178, 44, 34, SURF, INK, 2.5, 4)]
    b += [P("M1010 405H1064V426", INK, 2)]
    b += [R(1070, 306, 140, 96, SURF, INK, 2.5, 5), P("M1052 426H1228L1212 404H1068Z", INK, 2.5, SURF)]
    b += [P("M1084 384C1106 382 1112 336 1132 336C1152 336 1158 384 1196 384", S[0], 3)]
    # the record underneath
    b += [T(70, 500, "One start signal", 18, 700, RED), L(252, 478, 252, 640, RED, 3)]
    b += tracks(256, 516, 954, (18, 60, 34, 92))
    b += [T(70, 558 + 24 * 0, "Every device,", 18, 400, MID), T(70, 584, "one clock,", 18, 400, MID), T(70, 610, "bad trials kept", 18, 400, MID)]
    return page("hero", 1280, 670, b, "A conversation, a setup with a camera, a gripper and a force sensor, and the synchronised recording below")


def loop():
    b = [T(50, 62, "How a session runs", 32, 700), T(50, 94, "You make every decision in a dark box.", 20, 400, MID)]
    rows = [("Ask", [("What is the question?", "one to three questions", 0), ("What do you have?", "a phone and a ruler count", 0),
                     ("What do you expect?", "written down first", 0), ("What could hurt?", "and what stops it", 0)]),
            ("Test", [("Plan", "one card, plain words", 0), ("Yes to the plan", "", 1), ("Rate + latency test", "measure the measuring", 0),
                      ("Good enough", "", 1)]),
            ("Look", [("Yes to this run", "you run it, or the agent", 1), ("One trial", "a program runs it", 0),
                      ("All raw data", "and a sanity check", 0), ("Data looks right", "", 1)]),
            ("Decide", [("The plots that matter", "one to three", 0), ("Answers it?", "", 1), ("Limits set, list approved", "before it runs alone", 1),
                        ("Repeat", "you do something else", 0)])]
    W, H, X0, GX, Y0, DY = 238, 86, 150, 32, 128, 128
    for r, (n, items) in enumerate(rows):
        y = Y0 + r * DY
        b.append(T(50, y + 50, n, 22, 700, MID))
        for k, (t, s, d) in enumerate(items):
            x = X0 + k * (W + GX)
            b.append(R(x, y, W, H, INK if d else SURF, INK, 2.2, 5))
            b.append(T(x + W / 2, y + (39 if s else 51), t, 18.5, 700, DARK if d else INK, "middle"))
            if s:
                b.append(T(x + W / 2, y + 64, s, 16.5, 400, "#b4bac4" if d else MID, "middle"))
            if k < 3:
                b.append(L(x + W + 2, y + H / 2, x + W + GX - 2, y + H / 2, head=True))
        if r < 3:
            xe, ym = X0 + 3 * (W + GX) + W / 2, y + H + (DY - H) / 2
            b.append(P(f"M{xe} {y + H}V{ym}H{X0 + W / 2}V{y + DY - 3}", head=True))
    xa, yl = X0 + W + GX + W / 2, Y0 + 3 * DY + H
    b.append(P(f"M{xa} {yl}V{yl + 34}H30V{Y0 + DY + H / 2 - 24}H{X0 - 3}", RED, 3, head=True))
    b.append(T(xa + 18, yl + 41, "No: change one thing and go round again, while the setup still stands", 18, 700, RED))
    return page("loop", 1280, 668, b, "The session loop: ask, test, look, decide, with user decisions in dark boxes")


def sync():
    b = [T(50, 62, "Devices never start together", 32, 700), T(50, 94, "The starting pistol starts them. The clap shows when each one really began.", 20, 400, MID)]
    names = ["Force", "Robot", "Tracking", "Camera"]
    lat = (34, 118, 66, 160)
    x0, w = 190, 1030
    for part, y0 in ((0, 150), (1, 392)):
        b.append(T(50, y0 - 16, ("1  Record", "2  Remove latency, resample to the highest rate, trim")[part], 22, 700))
        lo = x0 + max(lat)
        for k, n in enumerate(names):
            yy = y0 + 22 + k * 38
            b.append(T(50, yy + 17, n, 18, 400, MID))
            step = (9, 18, 36, 72)[k]
            if part == 0:
                b.append(R(x0 + lat[k], yy, w - lat[k], 22, S[k], extra='fill-opacity=".16"'))
                t = x0 + lat[k]
                while t <= x0 + w:
                    b.append(L(t, yy, t, yy + 22, S[k], 2)); t += step
                b.append(L(x0, yy + 11, x0 + lat[k] - 9, yy + 11, RED, 2.5, head=True))
                b.append(C(x0 + lat[k], yy + 11, 7, BG, RED, 3))
            else:
                b.append(L(lo, yy + 11, x0 + w, yy + 11, LINE, 1.5))
                t, i = lo + 6, 0
                while t <= x0 + w:
                    real = (i % (step // 9)) == 0
                    b.append(C(t, yy + 11, 3.1, S[k] if real else BG, S[k], 1.4)); t += 9; i += 1
        b.append(L(x0 if part == 0 else lo, y0 + 4, x0 if part == 0 else lo, y0 + 182, RED, 3))
        b.append(T((x0 if part == 0 else lo) + 8, y0 + 8, ("start signal", "all running")[part], 17, 700, RED))
    b += [L(50, 612, 84, 612, RED, 2.5, head=True), T(94, 618, "latency", 17, 400, MID), C(206, 612, 7, BG, RED, 3), T(222, 618, "clap: first signal after the start", 17, 400, MID),
          C(528, 612, 5, INK, INK), T(542, 618, "measured", 17, 400, MID), C(662, 612, 5, BG, INK, 2), T(676, 618, "interpolated", 17, 400, MID),
          T(1230, 618, "schematic", 16, 400, MID, "end")]
    return page("sync", 1280, 650, b, "Latency per device after one start signal, then aligned on one clock")


def kinds():
    b = [T(50, 62, "Three kinds to start from", 32, 700), T(50, 94, "Ask what you control and what you measure. The machine is a detail.", 20, 400, MID)]
    X = (50, 455, 860)
    tt = [("Motion-controlled test", "Control position or angle,", "measure force", "arm, stage, XY table, tensile tester"),
          ("Moving robot", "Track it from outside,", "log sensors on board", "walker, crawler, rover, drone"),
          ("Characterization", "Give an input or only watch,", "record what it does", "actuator, material, any object")]
    for x, (a, p, q, e) in zip(X, tt):
        b.append(L(x, 128, x + 370, 128, INK, 3))
        b += [T(x, 402, a, 25, 700), T(x, 434, p, 19), T(x, 459, q, 19), T(x, 494, e, 17, 400, MID)]
    # 1 stage + force
    x = X[0] + 40
    b += [L(x, 170, x + 290, 170, INK, 5), R(x + 100, 156, 84, 42, SURF, INK, 2.5, 4), L(x + 142, 198, x + 142, 262, INK, 6),
          R(x + 112, 262, 60, 24, SURF, INK, 2.5, 3), R(x + 60, 296, 164, 50, SOFT, INK, 2.5, 8), L(x + 20, 350, x + 270, 350, INK, 4),
          L(x + 196, 178, x + 262, 178, S[0], 4), P(f"M{x + 250} 166L{x + 264} 178L{x + 250} 190", S[0], 4), L(x + 196, 226, x + 196, 286, RED, 3.5, head=True), T(x + 208, 262, "force", 18, 700, RED)]
    # 2 robot + tracking
    x = X[1] + 30
    b += camera(x + 42, 222) + camera(x + 290, 222, -1)
    b += [P(f"M{x + 66} 226L{x + 128} 242M{x + 266} 226L{x + 204} 242", LINE, 2)]
    b += [R(x + 120, 254, 92, 46, SURF, INK, 2.5, 8), P(f"M{x + 134} 300L{x + 118} 324L{x + 132} 346M{x + 198} 300L{x + 214} 324L{x + 200} 346"),
          C(x + 138, 244, 6, RED, RED), C(x + 166, 244, 6, RED, RED), C(x + 194, 244, 6, RED, RED), R(x + 150, 268, 32, 18, S[0]), L(x - 30, 350, x + 358, 350, INK, 4)]
    # 3 characterization
    x = X[2] + 20
    b += camera(x + 70, 222) + [L(x - 10, 350, x + 340, 350, INK, 4)]
    b += [P(f"M{x + 96} 208L{x + 178} 180M{x + 96} 222L{x + 178} 300", LINE, 2), R(x + 196, 150, 84, 16, INK),
          P(f"M{x + 238} 166C{x + 214} 184 {x + 262} 200 {x + 238} 218C{x + 214} 236 {x + 262} 252 {x + 238} 270", RED, 5), R(x + 216, 270, 44, 38, SURF, INK, 2.5, 3),
          P(f"M{x + 238} 310V334", S[0], 4), P(f"M{x + 228} 324L{x + 238} 336L{x + 248} 324", S[0], 4)]
    b += [L(x + 300, 150, x + 300, 336, INK, 2)] + [L(x + 300, yy, x + (312 if (yy - 150) % 62 else 320), yy, INK, 2) for yy in range(150, 337, 31)]
    b += [T(x + 180, 350, "input", 18, 700, RED) if False else ""]
    b += [L(50, 528, 1230, 528, LINE, 1.5), T(50, 562, "Also described: tasks, control, perception, people, learning, endurance, field, swarms, flow, making, model checks, living things.", 17.5, 400, MID)]
    return page("kinds", 1280, 590, b, "Three kinds of experiment: motion-controlled test, moving robot, characterization")


def hour():
    b = [T(50, 62, "Where the hours go", 32, 700), T(50, 94, "One exp hour = one hour of usable data. Aim for 2 to 3 bench hours per exp hour.", 20, 400, MID)]
    u = 80
    def bar(y, parts):
        x = 50
        for n, f, tc, label in parts:
            b.append(R(x, y, n * u, 62, f, INK, 2))
            if label:
                b.append(T(x + n * u / 2, y + 38, label, 17, 700, tc, "middle"))
            x += n * u
        return x
    b.append(T(50, 150, "Nothing terrible, yet 13.5", 22, 700)); b.append(T(1230, 150, "3 (trial time) × 1.5 (attempts) × 3 (campaigns)", 18, 400, MID, "end"))
    bar(166, [(1, INK, SURF, "data"), (2, SURF, INK, "preparing, reset"), (1.5, SOFT, INK, "bad trials"), (9, RED, SURF, "the campaign run twice more")])
    b.append(T(50, 286, "One campaign, mostly good trials: 2.5", 22, 700))
    bar(302, [(1, INK, SURF, "data"), (1.25, SURF, INK, "reset"), (.25, SOFT, INK, "")])
    x = 420
    for k, (a, c) in enumerate([("List the variables first", "a missed one reruns everything"), ("Record more than you need", "what was not recorded is gone"),
                                ("Look while it still stands", "minutes, not the next day")]):
        xx = 50 + k * 400
        b += [L(xx, 412, xx + 370, 412, INK, 3), T(xx, 446, a, 21, 700), T(xx, 474, c, 18, 400, MID)]
    b.append(T(1230, 340, "arithmetic examples, not measurements", 16, 400, MID, "end"))
    return page("exp-hour", 1280, 510, b, "Example of how one exp hour comes to cost 13.5 bench hours, and how it stays at 2.5")


def score():
    """Five parts of an orchestral opening, as a schematic: no clefs, key or rests. Pitches sit on the staff
    as they would under the usual clef of each instrument (treble, treble, treble, alto, bass)."""
    b = [T(50, 62, "An experiment is a symphony", 32, 700),
         T(50, 94, "Many instruments, one piece. Rhythm and melody make it music.", 20, 400, MID)]
    COL = ["#A8568F", "#0b0c0e", "#9a5b3c", "#B77F00", "#1A86A0"]
    u, sp, top, gap, xs0, x1 = 32, 7, 214, 84, 250, 1250
    beat = 300                      # the conductor's beat
    bar1 = beat + 20 + u            # first bar line; one quarter of upbeat before it
    step = lambda n: int(n[-1]) * 7 + "CDEFGAB".index(n[0])
    parts = [("Force sensor", "F3"), ("Robot", "E4"), ("Total power", "G2"), ("Camera", "E4"), ("Mocap", "E4")]
    vln = [("B5", -1, 1)]           # (pitch, start in quarters from bar 1, length in quarters)
    for k, (h, q) in enumerate([("G5", "E5"), ("C6", "A5"), ("F5", "D5"), ("B5", "E5"), ("G5", "B5"), ("D6", "F5"), ("A5", "C6")]):
        vln += [(h, 4 * k, 2)] + ([(q, 4 * k + 3, 1)] if k < 6 else [])
    flt = []                        # the winds answer each figure a beat later
    for k in range(7):
        flt += [(vln[2 * k][0], 4 * k + 1, 1), (vln[2 * k + 1][0], 4 * k + 2, 1)]
    hrn = [(n, 4 * k, 4) for k, n in enumerate(["B4", "C5", "B4", "B4", "B4", "D5", "C5"])]
    chords = [["E3", "G3", "B3", "E4"], ["E3", "A3", "C4", "E4"], ["F3", "A3", "B3", "D4"], ["G3", "B3", "E4", "G4"],
              ["E3", "G3", "B3", "E4"], ["G3", "B3", "D4", "G4"], ["E3", "A3", "C4", "E4"]]
    vla = [(c[m], 4 * k + 0.5 * e, 0.5) for k, c in enumerate(chords) for e, m in enumerate([0, 1, 2, 3, 2, 1, 2, 3])]
    bass = [(n, 4 * k + d, 1) for k, n in enumerate(["E3", "A2", "B2", "E3", "E3", "G2", "A2"]) for d in (0, 2)]
    for k, ((name, ref), notes) in enumerate(zip(parts, [vla, vln, bass, hrn, flt])):
        y, c = top + k * gap, COL[k]
        base = y + 4 * sp           # bottom line
        b.append(T(50, y + 2 * sp + 7, name, 20, 400, INK))
        b += [L(xs0, y + i * sp, x1, y + i * sp, LINE, 1.2) for i in range(5)]
        b += [L(bar1 + 4 * u * m, y, bar1 + 4 * u * m, y + 4 * sp, LINE, 1.2) for m in range(8)]
        pos = [(bar1 + t * u + 12, base - (step(n) - step(ref)) * sp / 2, ln, step(n) - step(ref)) for n, t, ln in notes]
        for g in range(0, len(pos), 4 if k == 0 else 1):
            grp = pos[g:g + (4 if k == 0 else 1)]
            beamy = min(q[1] for q in grp) - 26
            for nx, ny, ln, st in grp:
                for led in list(range(-2, st - 1, -2)) + list(range(10, st + 1, 2)):      # ledger lines
                    b.append(L(nx - 10, base - led * sp / 2, nx + 10, base - led * sp / 2, LINE, 1.2))
                b.append(f'<ellipse cx="{nx}" cy="{ny}" rx="{7 if ln == 4 else 6.2}" ry="4.4" transform="rotate(-20 {nx} {ny})" '
                         f'fill="{BG if ln >= 2 else c}" stroke="{c}" stroke-width="2"/>')
                if ln == 4:
                    continue
                if k == 0:
                    b.append(L(nx + 5.6, ny - 1.5, nx + 5.6, beamy, c, 1.8))
                elif st < 4:
                    b.append(L(nx + 5.6, ny - 1.5, nx + 5.6, ny - 26, c, 1.8))
                else:
                    b.append(L(nx - 5.6, ny + 1.5, nx - 5.6, ny + 26, c, 1.8))
            if k == 0:
                b.append(L(grp[0][0] + 5.6, beamy + 1.5, grp[-1][0] + 5.6, beamy + 1.5, c, 4))
    bot = top + 4 * gap + 4 * sp
    b += [L(beat, top - 64, beat, bot + 14, RED, 3.5), T(beat + 12, top - 48, "the conductor's beat: one start signal", 18, 700, RED)]
    b.append(T(beat + 12, bot + 40, "no part enters at exactly the same instant, and each keeps its own tempo: the sampling rate", 16, 400, MID))
    for xx, a, c, d in ((50, "Rhythm", "every timestamp on one beat", "Synchronized timestamps"),
                        (670, "Melody", "every part recorded true and in full", "High-fidelity recording")):
        b += [L(xx, bot + 84, xx + 560, bot + 84, INK, 3), T(xx, bot + 120, a, 23, 700), T(xx + 108, bot + 120, c, 19, 400, MID),
              T(xx, bot + 150, "first principle: " + d, 18, 700, RED)]
    return page("score", 1280, bot + 182, b, "An experiment drawn as a score: five devices as five parts after one beat")


def render(pages):
    """PNG from each SVG with a headless Chrome. Set CHROME_PATH if it is not found."""
    import shutil
    cands = [os.environ.get("CHROME_PATH"), shutil.which("chromium"), shutil.which("chromium-browser"),
             shutil.which("google-chrome"), r"C:\Program Files\Google\Chrome\Application\chrome.exe",
             r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
             "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"]
    exe = next((p for p in cands if p and os.path.exists(p)), None)
    if exe is None:
        print("SVGs written. No Chrome found for the PNGs: set CHROME_PATH to a Chrome or Chromium binary.")
        return
    for n, w, h in pages:
        r = subprocess.run([exe, "--headless=new", "--no-sandbox", "--allow-file-access-from-files", "--disable-gpu",
                            "--hide-scrollbars", "--force-device-scale-factor=2", f"--window-size={w},{h}",
                            f"--screenshot={OUT / (n + '.png')}", (OUT / (n + ".svg")).as_uri()],
                           capture_output=True, timeout=60)
        if r.returncode:
            print("render failed for", n, r.stderr.decode(errors="replace")[-200:])


if __name__ == "__main__":
    render([hero(), loop(), kinds(), hour(), score()])
