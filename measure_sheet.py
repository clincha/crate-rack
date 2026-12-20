import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Rectangle

fig = plt.figure(figsize=(8.27, 11.69))
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, 210)
ax.set_ylim(0, 297)
ax.axis("off")


def text(x, y, s, size=9, **kw):
    ax.text(x, y, s, fontsize=size, va="center", **kw)


def dim(x1, y1, x2, y2, letter):
    ax.annotate("", (x2, y2), (x1, y1), arrowprops=dict(arrowstyle="<->", lw=1.1, shrinkA=0, shrinkB=0))
    text((x1 + x2) / 2, (y1 + y2) / 2, letter, 13, ha="center", weight="bold",
         bbox=dict(boxstyle="circle,pad=0.25", fc="white", ec="black"))


def ext(x1, y1, x2, y2):
    ax.plot([x1, x2], [y1, y2], color="0.5", lw=0.6, ls="--")


def crate(x, rim_w, body_w, base_w, title):
    top, lip, bottom = 250, 241, 195
    mid = x + rim_w / 2
    ax.add_patch(Rectangle((x, lip), rim_w, top - lip, fc="0.8", ec="black", lw=1.4))
    ax.add_patch(Polygon([(mid - body_w / 2, lip), (mid + body_w / 2, lip), (mid + base_w / 2, bottom),
                          (mid - base_w / 2, bottom)], fc="0.93", ec="black", lw=1.4))
    text(mid, 281, title, 11, ha="center", weight="bold")
    return mid, top, lip, bottom


text(15, 290, "Tesco crate measurements (all in mm)", 16, weight="bold")

mid, top, lip, bottom = crate(27, 60, 48, 42, "END VIEW (short side)")
for x in (27, 87):
    ext(x, top, x, 266)
dim(27, 263, 87, 263, "D")
dim(mid - 24, 232, mid + 24, 232, "A")
ext(87, top, 98, top)
ext(87, lip, 98, lip)
dim(95, top, 95, lip, "")
text(99, 245.5, "B", 13, weight="bold")
ext(27, top, 14, top)
ext(mid - 21, bottom, 14, bottom)
dim(17, top, 17, bottom, "E")

mid, top, lip, bottom = crate(115, 80, 70, 64, "SIDE VIEW (long side)")
for x in (115, 195):
    ext(x, top, x, 266)
dim(115, 263, 195, 263, "F")
dim(mid - 35, 232, mid + 35, 232, "C")

text(15, 184, "A and C: measure the body just under the lip.   B: top of crate to underside of the lip.", 9)
text(15, 178, "E: total height, bottom to top, with the bale arms swung out of the way.", 9)


def table(y, widths, rows, h=10):
    for i, row in enumerate(rows):
        x = 15
        for w, cell in zip(widths, row):
            ax.add_patch(Rectangle((x, y - h * (i + 1)), w, h, fc="0.85" if i == 0 else "white", ec="black", lw=0.8))
            text(x + 2, y - h * (i + 0.5), cell, 10, weight="bold" if i == 0 else "normal")
            x += w


table(172, (12, 78, 45, 45), [
    ("", "Measurement", "Shorter crate", "Taller crate"),
    ("A", "Body width under lip", "", ""),
    ("B", "Lip depth", "", ""),
    ("C", "Body length under lip", "", ""),
    ("D", "Outer width at lip", "", ""),
    ("E", "Overall height", "", ""),
    ("F", "Outer length at lip", "", ""),
    ("", "How many of this size", "", ""),
])

text(15, 85, "Checks", 11, weight="bold")
for i, s in enumerate(("Lip runs the full length of both long sides?   yes / no   (gaps: ____________ )",
                       "Bale arms stick out below or beside the lip?   yes / no",
                       "Bale arms add height?   yes / no   (by ______ mm)")):
    text(15, 78 - 7 * i, s, 10)

text(15, 54, "Space for the rack", 11, weight="bold")
table(50, (90, 45, 45), [
    ("", "Rack needs", "Space I have"),
    ("Width", "874", ""),
    ("Height", "1214", ""),
    ("Depth (plus about 600 to pull a crate out)", "596", ""),
], h=9)

fig.savefig("measure-sheet.pdf")
fig.savefig("measure-sheet.png", dpi=110)
