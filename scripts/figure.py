#!/usr/bin/env python3
"""Dipole moment of p-nitroaniline against the electric field: figure.py <outputs before> <outputs after> <figure without ending>"""
import sys
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator
from table import read
plt.rcParams.update({"font.family": "Liberation Sans", "font.size": 9, "mathtext.fontset": "custom", "mathtext.it": "Liberation Sans:italic"})
a, b, out = sys.argv[1:4]; n = "p-nitroaniline"; F = [-4, -2, 0, 2, 4]
z = lambda d, how: [-read(f"{d}/{n}_{how}_{f:+d}.out" if f else f"{d}/{n}_no_field.out")[0] for f in F]
fig, ax = plt.subplots(figsize=(3.4, 2.5))
ax.plot(F, z(a, "potential"), "s--", color="#d62728", ms=5, lw=1.2, label="EXTERNAL_POTENTIAL, current CP2K master")
ax.plot(F, z(b, "potential"), "o-", color="#1f77b4", ms=7, lw=1.2, label="EXTERNAL_POTENTIAL, this pull request")
ax.plot(F, z(b, "efield"), "x", color="black", ms=5, label="EFIELD (reference)")
ax.set(xlabel="Electric field (V/nm)", ylabel="|Dipole moment| (Debye)", ylim=(4, 15)); ax.xaxis.set_major_locator(MultipleLocator(2)); ax.yaxis.set_major_locator(MultipleLocator(2))
ax.grid(True, color="0.85", linewidth=0.5); ax.set_axisbelow(True)
ax.legend(frameon=True, fancybox=False, edgecolor="black", facecolor="white", framealpha=1, fontsize=7, loc="upper right")
fig.tight_layout(); fig.savefig(out + ".png", dpi=250); fig.savefig(out + ".pdf")
