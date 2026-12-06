import os
import re
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
import numpy as np

R1 = R2 = 15e3
C1, C2 = 220e-9, 100e-9
FC_TEO = 74.86
FC_AC = 74.846
FC_MED = 74.01

f_tran = np.array([10, 20, 37.43, 50, 67.37, 82.34, 100, 149.71, 200, 500, 1000])
g_tran = np.array([0.0136, 0.0351, -0.1102, -0.6088, -2.1103, -4.0106,
                   -6.4987, -12.8810, -17.8367, -33.7685, -45.8170])


def leer_ltspice(ruta):
    f, g = [], []
    with open(ruta, encoding="cp1252", errors="ignore") as fh:
        for linea in fh:
            m = re.match(r"\s*([0-9.eE+-]+)\s+\(([-0-9.eE+]+)dB", linea)
            if m:
                f.append(float(m.group(1)))
                g.append(float(m.group(2)))
    return np.array(f), np.array(g)


def curva_teorica():
    f = np.logspace(0, 4, 401)
    s = 2j * np.pi * f
    h = 1 / (s**2 * R1 * R2 * C1 * C2 + s * C2 * (R1 + R2) + 1)
    return f, 20 * np.log10(np.abs(h))


ruta = sys.argv[1] if len(sys.argv) > 1 else "Lab4_G06.txt"
if os.path.exists(ruta):
    f_ac, g_ac = leer_ltspice(ruta)
    etiqueta_ac = "Análisis AC (LTspice)"
else:
    f_ac, g_ac = curva_teorica()
    etiqueta_ac = "Análisis AC (función de transferencia)"

coma = FuncFormatter(lambda v, _: f"{v:g}".replace(".", ","))

fig, ax = plt.subplots(figsize=(8, 4.8), dpi=200)
ax.semilogx(f_ac, g_ac, color="#1f4e79", lw=1.8, label=etiqueta_ac)
ax.plot(f_tran, g_tran, "o", ms=6, mfc="#e07b00", mec="black", mew=0.7,
        label="Análisis transitorio (Tabla 3)")
ax.axhline(-3, color="gray", ls="--", lw=0.9)
ax.axvline(FC_TEO, color="gray", ls=":", lw=0.9)
ax.annotate("−3 dB", xy=(1.2, -3),