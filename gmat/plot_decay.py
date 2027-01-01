"""Plot the altitude loss from drag that cubesat_lifetime.script reports."""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

HERE = Path(__file__).parent
EARTH_RADIUS = 6378.137    # km

rows = [line.split() for line in (HERE / "output" / "cubesat_decay.txt").read_text().splitlines()]
data = np.array([[float(v) for v in r] for r in rows if r and r[0][0].isdigit()])
day, altitude = data[:, 0], data[:, 1] - EARTH_RADIUS

print(f"mean altitude: {altitude[0]:.1f} km at the start, {altitude[-1]:.1f} km after {day[-1]:.0f} days")

fig, ax = plt.subplots(figsize=(8, 4.5))
ax.plot(day, altitude, lw=2.5, color="#1f5fc4")
ax.set_xlabel("Days since 1 June 2025")
ax.set_ylabel("Mean altitude (km)")
ax.set_title("1U CubeSat altitude with drag, F10.7 = 150")
ax.grid(alpha=0.3)
fig.tight_layout()
fig.savefig(HERE.parent / "plots" / "altitude_decay.png", dpi=150)
