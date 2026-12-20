import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
import struct


def load(path):
    data = open(path, "rb").read()
    if data[:5] == b"solid":
        pts = [list(map(float, l.split()[1:])) for l in data.decode().splitlines() if l.strip().startswith("vertex")]
        return np.array(pts).reshape(-1, 3, 3)
    n = struct.unpack("<I", data[80:84])[0]
    tris = np.frombuffer(data[84:], dtype=np.dtype([("n", "<3f4"), ("v", "<9f4"), ("a", "<u2")]), count=n)
    return tris["v"].reshape(-1, 3, 3).astype(float)


fig = plt.figure(figsize=(11, 7))
for i, (elev, azim, title) in enumerate([(18, -55, "Front 3/4"), (0, -90, "Front")]):
    ax = fig.add_subplot(1, 2, i + 1, projection="3d")
    for path, color, alpha in [("rack.stl", "#c9a26b", 1.0), ("crates.stl", "#2e8b57", 0.9)]:
        t = load(path)
        ax.add_collection3d(Poly3DCollection(t, facecolor=color, edgecolor="#333", linewidths=0.2, alpha=alpha))
    ax.set_xlim(0, 900); ax.set_ylim(0, 900); ax.set_zlim(0, 1214)
    ax.set_box_aspect((900, 900, 1214))
    ax.view_init(elev, azim)
    ax.set_axis_off()
    ax.set_title(title)
fig.tight_layout()
fig.savefig("preview.png", dpi=130)
