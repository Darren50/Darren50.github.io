#!/usr/bin/env python3
"""Homemade lidar: one 360-degree sweep with the TF-Luna on the 28BYJ-48, then unwind.

Saves scan.png (picture) and scan.csv (points, same format as compare.py uses).
Run on the Pi:  python3 scan.py
"""
import csv
import math
import time

import serial
from gpiozero import OutputDevice
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

VIEW_CM = 150          # both plots use the same scale: -150 to +150 cm
STEPS = 4096           # half-steps per turn (calibrate: often about 4076)
READ_EVERY = 16        # take a reading every 16 steps (about 256 per turn)
STEP_DELAY = 0.0015    # seconds per half-step (about 6 s per turn)

pins = [OutputDevice(p) for p in (17, 27, 22, 23)]   # Pi pins 11, 13, 15, 16
seq = [[1, 0, 0, 0], [1, 1, 0, 0], [0, 1, 0, 0], [0, 1, 1, 0],
       [0, 0, 1, 0], [0, 0, 1, 1], [0, 0, 0, 1], [1, 0, 0, 1]]
ser = serial.Serial("/dev/ttyAMA0", 115200, timeout=0.1)  # TF-Luna on pins 8 and 10


def read_cm():
    """Latest TF-Luna distance in cm, or None if no valid frame or weak signal."""
    ser.reset_input_buffer()
    for _ in range(30):
        if ser.read(1) == b"Y" and ser.read(1) == b"Y":
            d = ser.read(7)
            if len(d) == 7 and (0x59 + 0x59 + sum(d[:6])) & 0xFF == d[6]:
                dist = d[0] + d[1] * 256
                strength = d[2] + d[3] * 256
                if strength >= 100 and strength != 65535:
                    return dist
    return None


def step(i):
    for p, v in zip(pins, seq[i % 8]):
        p.value = v
    time.sleep(STEP_DELAY)


points = []                                   # (angle_deg, distance_cm)
for i in range(STEPS):
    step(i)
    if i % READ_EVERY == 0:
        cm = read_cm()
        if cm and 20 <= cm <= 800:
            points.append((360.0 * i / STEPS, cm))

for i in range(STEPS, 0, -1):                 # turn back so the cable unwinds
    step(i)
for p in pins:
    p.off()

with open("scan.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["turn", "angle_deg", "distance_cm"])
    for a, cm in points:
        w.writerow([0, f"{a:.2f}", cm])

xs = [cm * math.cos(math.radians(a)) for a, cm in points]
ys = [cm * math.sin(math.radians(a)) for a, cm in points]
plt.figure(figsize=(6, 6))
plt.scatter(xs, ys, s=4)
plt.scatter([0], [0], c="red")
plt.xlim(-VIEW_CM, VIEW_CM)
plt.ylim(-VIEW_CM, VIEW_CM)
plt.gca().set_aspect("equal")
plt.grid(alpha=0.3)
plt.xlabel("x (cm)")
plt.ylabel("y (cm)")
plt.title(f"Homemade lidar: {len(points)} points")
plt.savefig("scan.png", dpi=120)
print(len(points), "points saved to scan.png and scan.csv")
