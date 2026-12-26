#!/usr/bin/env python3
"""RPLIDAR A1: grab a few turns and plot them on the same scale as scan.py.

Saves rp_scan.png (picture) and rp_scan.csv (points, same format as compare.py uses).
Run on the Pi:  python3 rp_scan.py
"""
import csv
import math

from rplidar import RPLidar
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

VIEW_CM = 150          # same scale as scan.py
TURNS = 3              # how many turns to keep

lidar = RPLidar("/dev/ttyUSB0")
rows = []                                     # (turn, angle_deg, distance_cm)
try:
    for turn, scan in enumerate(lidar.iter_scans()):
        for quality, angle, mm in scan:
            if mm > 0:
                rows.append((turn, angle, mm / 10))
        if turn + 1 >= TURNS:
            break
finally:
    lidar.stop()
    lidar.stop_motor()
    lidar.disconnect()

with open("rp_scan.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["turn", "angle_deg", "distance_cm"])
    for t, a, cm in rows:
        w.writerow([t, f"{a:.2f}", f"{cm:.1f}"])

# The RPLIDAR counts angles clockwise and scan.py counts anticlockwise,
# so flip the angle here to draw both maps the same way round.
xs = [cm * math.cos(math.radians(-a)) for _, a, cm in rows]
ys = [cm * math.sin(math.radians(-a)) for _, a, cm in rows]
plt.figure(figsize=(6, 6))
plt.scatter(xs, ys, s=2)
plt.scatter([0], [0], c="red")
plt.xlim(-VIEW_CM, VIEW_CM)
plt.ylim(-VIEW_CM, VIEW_CM)
plt.gca().set_aspect("equal")
plt.grid(alpha=0.3)
plt.xlabel("x (cm)")
plt.ylabel("y (cm)")
plt.title(f"RPLIDAR A1: {len(rows)} points")
plt.savefig("rp_scan.png", dpi=120)
print(len(rows), "points saved to rp_scan.png and rp_scan.csv")
