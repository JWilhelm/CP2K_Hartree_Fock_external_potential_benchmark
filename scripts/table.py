#!/usr/bin/env python3
"""Dipole moment along the field and forces with DFT%EXTERNAL_POTENTIAL against DFT%EFIELD: table.py <folder with outputs> [...]"""
import glob, os, re, sys
def read(f):
    if not os.path.exists(f): return None
    t = open(f, errors="replace").read(); d = re.findall(r"X=\s*\S+\s+Y=\s*\S+\s+Z=\s*(\S+)", t)
    F = [float(x) for l in re.findall(r"^\s*FORCES\|\s+\d+\s+(.*)$", t, re.M) for x in l.split()[:3]]
    return (float(d[-1]), F) if d and F else None
if __name__ == "__main__":
    for D in sys.argv[1:]:
        print(D); print(f"{'molecule':20s}{'V/nm':>5s}{'no field':>10s}{'EFIELD':>10s}{'EXT_POT':>10s}  Debye; largest force difference (Ha/bohr)")
        for f in sorted(glob.glob(f"{D}/*_efield_*.out")):
            n, F = os.path.basename(f)[:-4].split("_efield_"); a, b, c = read(f), read(f.replace("efield", "potential")), read(f"{D}/{n}_no_field.out")
            if not (a and b and c): print(n, F, "missing"); continue
            print(f"{n:20s}{F:>5s}{c[0]:10.4f}{a[0]:10.4f}{b[0]:10.4f}  {max(abs(x - y) for x, y in zip(a[1], b[1])):.1e}")
