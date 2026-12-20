from build123d import Box, Pos, Compound, export_step, export_stl
from collections import Counter

RIM_L, RIM_W = 600, 400
BODY_L, BODY_W = 570, 370
# (height, lip depth): measurements/2026-12-20.md
TALL, SHORT = (240, 65), (190, 50)
DROP = max(h - lip for h, lip in (TALL, SHORT))
LIP = max(lip for _, lip in (TALL, SHORT))

T = 18
DEPTH = 560
BODY_GAP, CLEAR_H = 2, 15
RUNNER_H, RAIL_H, BASE = 40, 70, 72
COLS, ROWS = 2, 4

bay_w = BODY_W + 2 * BODY_GAP + 2 * T
pitch = DROP + LIP + CLEAR_H
width = COLS * bay_w + (COLS + 1) * T
tops = [BASE + DROP + r * pitch for r in range(ROWS)]
height = tops[-1] + LIP + CLEAR_H + RAIL_H

assert bay_w >= RIM_W + 6, "rim will jam between uprights"
assert (RIM_W - (bay_w - 2 * T)) / 2 - (bay_w - RIM_W) / 2 >= 6, "rim barely catches: thinner runners"


def panel(name, dx, dy, dz, x, y, z):
    p = Pos(x + dx / 2, y + dy / 2, z + dz / 2) * Box(dx, dy, dz)
    p.label = name
    return p


parts = [panel("upright", T, DEPTH, height, i * (bay_w + T), 0, 0) for i in range(COLS + 1)]
for c in range(COLS):
    left = T + c * (bay_w + T)
    for top in tops:
        for x in (left, left + bay_w - T):
            parts.append(panel("runner", T, DEPTH, RUNNER_H, x, 0, top - RUNNER_H))
for z in (0, (height - RAIL_H) / 2, height - RAIL_H):
    parts.append(panel("back rail", width, T, RAIL_H, 0, DEPTH, z))
for z in (0, height - RAIL_H):
    parts.append(panel("front rail", width, T, RAIL_H, 0, -T, z))



def crate(c, r, size):
    h, lip = size
    x = T + c * (bay_w + T) + (bay_w - RIM_W) / 2
    y = DEPTH - RIM_L
    rim = Pos(x + RIM_W / 2, y + RIM_L / 2, tops[r] + lip / 2) * Box(RIM_W, RIM_L, lip)
    body = Pos(x + RIM_W / 2, y + RIM_L / 2, tops[r] - (h - lip) / 2) * Box(BODY_W, BODY_L, h - lip)
    return rim + body


def overlap(solid):
    hits = (solid & p for p in parts)
    return sum(s.volume for hit in hits if hit for s in hit.solids())


clash = sum(overlap(crate(c, r, size)) for c in range(COLS) for r in range(ROWS) for size in (TALL, SHORT))
assert clash < 1, f"crate/rack overlap: {clash:.1f} mm3"
assert tops[0] - DROP >= RAIL_H and tops[-1] + LIP <= height - RAIL_H, "front rail blocks a crate"

slots = [(c, r) for r in range(ROWS) for c in range(COLS)]
crates = [crate(c, r, size) for (c, r), size in zip(slots, [TALL] * 3 + [SHORT] * 4)]

export_step(Compound(children=parts), "rack.step")
export_stl(Compound(children=parts), "rack.stl")
export_stl(Compound(children=crates), "crates.stl")

cuts = Counter()
for p in parts:
    s = p.bounding_box().size
    cuts[(p.label, tuple(sorted(round(v) for v in (s.X, s.Y, s.Z))))] += 1
print(f"overall: {width} W x {DEPTH + 2 * T} D x {height} H mm")
for (name, d), n in cuts.items():
    print(f"{n} x {name}: {d[0]} x {d[1]} x {d[2]}")
