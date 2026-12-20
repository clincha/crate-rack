import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

SHEET_L, SHEET_W, KERF = 2440, 1220, 3
UPRIGHT, RAIL, RUNNER = (1162, 560), (874, 70), (560, 40)
B, C = 560 + KERF, 2 * (560 + KERF)
AFTER = UPRIGHT[0] + KERF

parts = [("Upright", 0, 0, UPRIGHT), ("Upright", AFTER, 0, UPRIGHT), ("Upright", 0, B, UPRIGHT)]
parts += [("Rail", AFTER, B + i * 73, RAIL) for i in range(3)]
parts += [("Runner", AFTER + j * 563, B + 219 + i * 43, RUNNER) for i in range(7) for j in range(2)]
parts += [("Rail", i * 877, C, RAIL) for i in range(2)]
parts += [("Runner", 2 * 877, C + i * 43, RUNNER) for i in range(2)]

assert [sum(n == p[0] for p in parts) for n in ("Upright", "Rail", "Runner")] == [3, 5, 16]
for i, (_, x, y, (w, h)) in enumerate(parts):
    assert x + w <= SHEET_L and y + h <= SHEET_W
    for _, x2, y2, (w2, h2) in parts[i + 1:]:
        assert x + w + KERF <= x2 or x2 + w2 + KERF <= x or y + h + KERF <= y2 or y2 + h2 + KERF <= y

fig, ax = plt.subplots(figsize=(11.69, 8.27))
ax.add_patch(Rectangle((0, 0), SHEET_L, SHEET_W, fc="0.85", ec="black"))
colours = {"Upright": "#e8cfa0", "Rail": "#a9c8e8", "Runner": "#bfe0b0"}
for name, x, y, (w, h) in parts:
    ax.add_patch(Rectangle((x, y), w, h, fc=colours[name], ec="black", lw=0.7))
    ax.text(x + w / 2, y + h / 2, f"{name} {w} x {h}", ha="center", va="center", fontsize=12 if h > 100 else 6.5)
ax.set_xlim(-10, SHEET_L + 10)
ax.set_ylim(SHEET_W + 10, -10)
ax.set_aspect("equal")
ax.axis("off")
ax.set_title("Crate rack cut sheet: one 2440 x 1220 x 18 mm sheet (3 mm kerf, grey is waste)\n"
             "Cut first: two 560 mm rips along the full length")
fig.tight_layout()
fig.savefig("cut-sheet.pdf")
fig.savefig("cut-sheet.png", dpi=120)
