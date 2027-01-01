<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img src="assets/banner-light.svg" alt="1U CubeSat design" width="100%">
</picture>

# 1U CubeSat design

A 10 x 10 x 10 cm satellite for microgravity experiments and Earth observation over India. Designed by Tejas A R.

<table>
<tr>
<td width="50%"><img src="cad/Cubesat.png" alt="CubeSat model in Siemens NX"><br>CubeSat model in Siemens NX</td>
<td width="50%"><img src="assets/gmat_orbit.png" alt="Orbit in GMAT"><br>Orbit in GMAT</td>
</tr>
<tr>
<td width="50%"><img src="plots/dose_vs_shielding.png" alt="Radiation dose against shielding"><br>Radiation dose against shielding, from OMERE</td>
<td width="50%"><img src="plots/altitude_decay.png" alt="Altitude loss from drag"><br>Altitude loss from drag, from GMAT</td>
</tr>
</table>

| | |
|---|---|
| Orbit | Sun-synchronous, 550 km, 97.6°, ascending node at 10:30 |
| Mass | 1.275 kg |
| Payload | 5 MP camera on a 2-axis gimbal, sealed microgravity capsule |
| Radio | UHF at 9.6 kbps, S-band at 1 Mbps |

## Files

- `report/`: the full design report
- `cad/`: picture of the NX model (the CAD files are not included)
- `gmat/`: orbit scripts, results and a plotting script
- `radiation/omere/`: OMERE 5.9 output
- `radiation/plot_dose.py`: reads the OMERE dose file and plots it

## Orbit (GMAT)

| Script | What it does |
|---|---|
| `cubesat_orbit.script` | One week in orbit: passes over Bengaluru and time in shadow |
| `cubesat_lifetime.script` | Drag over 180 days |
| `first_run.script` | The first one-day run, used in the report |

- **Passes:** 18 passes over Bengaluru in 7 days above 5° elevation, the longest 9.7 minutes. That is 2 to 3 a day; the report estimated 4 to 6.
- **Shadow:** up to 34 minutes per orbit.
- **Drag:** the mean altitude drops 5.7 km in 180 days at F10.7 = 150.

`first_run.script` still has GMAT's default 850 kg mass and 15 m² drag area. The two newer scripts use the real satellite, 1.275 kg and 0.01 m². The defaults give more drag for the mass, about 13 km lost in 180 days, so the report's result of a stable orbit for six months still holds.

Open a script in GMAT and press Run. The text files go to GMAT's output folder. Copy `cubesat_decay.txt` to `gmat/output/` before running `gmat/plot_decay.py`.

## Radiation (OMERE)

One year at 500 km and 98°, with the AE8 Max, AP8 Min and ESP (90 %) models.

| Aluminium shield | Dose per year | Time to 20 krad |
|---|---|---|
| 1 mm | 7.3 krad | 2.7 years |
| 2 mm | 2.8 krad | 7.3 years |
| 3 mm | 1.4 krad | 14.7 years |

- These numbers use the 10-orbit run. The 100-orbit run gives slightly lower doses at 1 mm.
- Solar cells (GaAs/Ge, 50 µm cover glass) keep 97.8 % of their power after a year.
- The OMERE runs are 50 km lower than the 550 km design orbit.

Both Python scripts need NumPy and Matplotlib.
