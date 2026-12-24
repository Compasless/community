"""The pictures in the discussions, drawn from the numbers in the posts. python3 art/make.py  (needs matplotlib)"""
import csv, io, os
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib import font_manager
fonts = []
for p in os.environ.get("FONTS", "").split(":"):  # Archivo regular and bold, if you have them
    if p: font_manager.fontManager.addfont(p); fonts.append(font_manager.FontProperties(fname=p).get_name())
BG, INK, DIM, LINE, BLUE, RED, AMBER, TEAL = "#04070b", "#eef3f8", "#93a4b5", "#1d2a36", "#3b8bff", "#ff5747", "#ffb340", "#2fc4b2"
plt.rcParams.update({"font.family": fonts[:1] + ["DejaVu Sans"], "font.size": 17, "text.color": INK, "axes.labelcolor": DIM, "xtick.color": DIM, "ytick.color": DIM, "axes.facecolor": BG, "figure.facecolor": BG, "axes.edgecolor": LINE, "savefig.facecolor": BG})
here = os.path.dirname(os.path.abspath(__file__))
def fig(title, sub, h=5.6):
    f, a = plt.subplots(figsize=(12, h), dpi=130); f.subplots_adjust(left=.07, right=.96, top=.74, bottom=.13); f.text(.045, .90, title, fontsize=29, weight="bold"); f.text(.045, .825, sub, fontsize=17, color=DIM); [a.spines[s].set_visible(False) for s in a.spines]; a.tick_params(length=0); return f, a
def save(f, n): f.savefig(f"{here}/{n}.png"); plt.close(f); print(n)
# How old the picture is
f, a = fig("The camera answered instantly.", "How old the picture was, after 400 ms of being busy. One camera, ten goes each."); v = [("Just ask for one", 396.1, RED), ("Empty the queue, take the last", 348.1, RED), ("A thread that only empties it", 16.9, BLUE), ("Empty it, then wait 28 ms", 12.0, TEAL)]
for i, (n, x, c) in enumerate(v): a.barh(-i, x, .56, color=c); a.text(4, -i + .37, n, color=INK, fontsize=16, va="bottom"); a.text(x + 6, -i, f"{x} ms", va="center", weight="bold", fontsize=20, color=c)
a.set(xlim=(0, 460), ylim=(-3.45, .95), xticks=[], yticks=[]); save(f, "frame-age")
# Which dwell notices
f, a = fig("At 160 ms it never arrives.", "A robot sitting still on its goal: how long until it says so. Simulated.")
for i, (n, was, now, words) in enumerate([("a picture every 120 ms", .40, (.40, .40), "0.40 s"), ("every 140 ms", .40, (.44, .44), "0.44 s"), ("every 160 to 240 ms", 6, (.50, .80), "0.5 to 0.8 s")]):
    a.barh(-i + .2, was, .36, color=RED if was == 6 else DIM); a.barh(-i - .2, now[0], .36, color=BLUE); a.barh(-i - .2, now[1] - now[0], .36, left=now[0], color=BLUE, alpha=.45); a.text(-.08, -i, n, ha="right", va="center", fontsize=16, color=INK); a.text(now[1] + .08, -i - .2, words, va="center", color=BLUE, weight="bold")
    a.text(3 if was == 6 else was + .08, -i + .2, "restart the clock: still waiting after 6 s" if was == 6 else "0.40 s", va="center", ha="center" if was == 6 else "left", color="#1a0503" if was == 6 else DIM, weight="bold")
a.text(6, .55, "top: restart the clock.  bottom: pause it", ha="right", color=DIM, fontsize=15); a.set(xlim=(-1.75, 6), xticks=[], yticks=[]); save(f, "dwell")
# The shake
f, a = fig("The loudest part was the one holding still.", "Share of the depth output between 1 and 3 Hz, in a 30 cm hold. Pool, 18 December 2026.", 4.4)
for i, (n, x, c) in enumerate([("Before", 59, RED), ("After", 6, BLUE)]): a.barh(-i, 100, .5, color="#0c141c"); a.barh(-i, x, .5, color=c); a.text(-1.5, -i, n, ha="right", va="center", fontsize=18); a.text(x + 1.4, -i, f"{x} %", va="center", weight="bold", fontsize=22, color=c)
a.set(xlim=(-9, 100), xticks=[], yticks=[]); save(f, "shake")
# Turn three
rows = list(csv.DictReader(open(here + "/turns.csv"))); f, a = fig("Turn three is always the shortest.", "Five runs, three quarter turns each, from the board's compass. We asked for 90° every time.", 6)
a.axhline(90, color=TEAL, lw=2, ls=(0, (2, 4))); a.text(3.33, 90.02, "asked", color=TEAL, va="bottom", ha="right")
for r in rows:
    y = [float(r[f"turn_{k}_deg"]) for k in (2, 3, 4)]; a.plot([1, 2, 3], y, color="#54697d", lw=2, zorder=1); a.scatter([1, 2, 3], y, s=130, color=[INK, AMBER, INK], zorder=2)
a.set(xlim=(.7, 3.35), ylim=(88.1, 90.35), xticks=[1, 2, 3], yticks=[88.5, 89, 89.5, 90]); a.set_xticklabels(["turn 2", "turn 3", "turn 4"]); a.set_yticklabels(["88.5°", "89°", "89.5°", "90°"]); a.grid(axis="y", color=LINE); a.set_axisbelow(True); save(f, "turn-three")
# The nod
f, a = fig("Five orders. None of them said “go deeper”.", "The depth it thought we wanted. Pool, 15 December 2026. Ends measured, steps even."); x = [0]; y = [20]
for i in range(1, 6): x += [i, i]; y += [y[-1], 20 + i * 3.8]
x += [5.7]; y += [39]; a.fill_between(x, y, 0, color=TEAL, alpha=.10); a.plot(x, y, color=AMBER, lw=6, solid_joinstyle="round"); a.axhline(20, color=TEAL, lw=2, ls=(0, (2, 4))); a.text(.05, 18.6, "20 cm, what we asked", color=TEAL); a.text(5.7, 37.2, "39 cm", ha="right", va="bottom", color=AMBER, weight="bold", fontsize=24); a.set(ylim=(45, 0), xlim=(0, 5.75), yticks=[], xticks=[1, 2, 3, 4, 5]); a.set_xticklabels([f"order {i}" for i in range(1, 6)]); save(f, "nod")
# Sunlight
f, a = fig("Standing still, at 37 centimetres a second.", "How wrong the floor tracker is when drawn sunlight crosses the floor. Simulated, not yet swum.", 5.8)
for i, (n, x1, x2) in enumerate([("Tiles", 37.5, .18), ("Plain grain", 39.8, .17), ("Turning 30°/s", 36.0, .18), ("Steep waves", 37.6, .28)]): a.barh(-i + .19, x1, .34, color=RED); a.barh(-i - .19, x2, .34, color=BLUE); a.text(-.6, -i, n, ha="right", va="center", fontsize=16); a.text(x1 + .4, -i + .19, f"{x1}", va="center", color=RED, weight="bold"); a.text(x2 + .4, -i - .19, f"{x2} with the second look", va="center", color=BLUE, weight="bold")
a.set(xlim=(-7, 44), xticks=[], yticks=[]); save(f, "sunlight")
