"""Plot the OMERE total dose curve and list how long each shield keeps the dose under 20 krad."""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

HERE = Path(__file__).parent
LIMIT_KRAD = 20.0      # limit for off-the-shelf parts, from the design report


def read_dose(path):
    """Shield thickness (mm Al), electron, proton, solar and total dose (rad per year)."""
    rows = []
    for line in path.read_text(encoding="latin-1").splitlines():
        if line.lstrip().startswith("#") or not line.strip():
            continue
        values = [float(v) for v in line.split()]
        if len(values) == 9:
            rows.append(values)
        elif rows:
            break
    d = np.array(rows)
    return d[:, 0], d[:, 1], d[:, 2], d[:, 3], d[:, 8]


t, electrons, protons, solar, total = read_dose(HERE / "omere" / "dose_10_orbits.dos")

print("shield (mm)  dose (krad/year)  years to 20 krad")
for mm in (0.5, 1, 2, 3, 4):
    krad = total[np.argmin(abs(t - mm))] / 1000
    print(f"{mm:10.1f}  {krad:16.2f}  {LIMIT_KRAD / krad:16.1f}")

fig, ax = plt.subplots(figsize=(8, 5))
ax.loglog(t, total / 1000, lw=2.5, color="#16202c", label="Total")
ax.loglog(t, electrons / 1000, color="#1f5fc4", label="Trapped electrons")
ax.loglog(t, protons / 1000, color="#b86a00", label="Trapped protons")
ax.loglog(t, solar / 1000, color="#13735b", label="Solar protons")
ax.axhline(LIMIT_KRAD, color="#bd3524", ls="--", lw=1.2, label="20 krad limit")
ax.set_xlim(0.1, 20)
ax.set_ylim(1e-3, 300)
ax.set_xlabel("Aluminium shield (mm)")
ax.set_ylabel("Dose in silicon, one year (krad)")
ax.set_title("Dose against shielding, 500 km and 98°")
ax.grid(alpha=0.3, which="both")
ax.legend()
fig.tight_layout()
fig.savefig(HERE.parent / "plots" / "dose_vs_shielding.png", dpi=150)
