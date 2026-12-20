from build123d import Box, Pos, Compound, export_step, export_stl
from collections import Counter

CRATE_L, CRATE_W, CRATE_H = 600, 400, 199
CLEAR_W, CLEAR_H = 10, 10
T, BACK_T = 18, 9
COLS, ROWS = 2, 4

bay_w = CRATE_W + 2 * CLEAR_W
bay_h = CRATE_H + 2 * CLEAR_H
depth = CRATE_L
width = COLS * bay_w + (COLS + 1) * T
height = ROWS * bay_h + (ROWS + 1) * T


def panel(name, dx, dy, dz, x, y, z):
    p = Pos(x + dx / 2, y + dy / 2, z + dz / 2) * Box(dx, dy, dz)
    p.label = name
    return p


parts = []
for i in range(COLS + 1):
    parts.append(panel("upright", T, depth, height, i * (bay_w + T), 0, 0))
for c in range(COLS):
    for r in range(ROWS + 1):
        parts.append(panel("shelf", bay_w, depth, T, T + c * (bay_w + T), 0, r * (bay_h + T)))
parts.append(panel("back", width, BACK_T, height, 0, depth, 0))

crates = []
for c in range(COLS):
    for r in range(ROWS):
        x = T + c * (bay_w + T) + CLEAR_W
        z = T + r * (bay_h + T) + CLEAR_H
        crates.append(panel("crate", CRATE_W, CRATE_L, CRATE_H, x, 0, z))

export_step(Compound(children=parts), "rack.step")
export_stl(Compound(children=parts), "rack.stl")
export_stl(Compound(children=crates), "crates.stl")

cuts = Counter()
for p in parts:
    d = sorted(round(v) for v in (p.bounding_box().size.X, p.bounding_box().size.Y, p.bounding_box().size.Z))
    cuts[(p.label, tuple(d))] += 1
print(f"overall: {width} W x {depth + BACK_T} D x {height} H mm")
for (name, d), n in cuts.items():
    print(f"{n} x {name}: {d[0]} x {d[1]} x {d[2]}")
