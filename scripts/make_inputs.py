#!/usr/bin/env python3
"""Inputs of the benchmark: Hartree-Fock molecules in a uniform electric field along z, given as DFT%EXTERNAL_POTENTIAL or as DFT%EFIELD."""
import os
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "inputs"); os.makedirs(OUT, exist_ok=True)
AU = 514.220675                                  # V/nm per atomic unit of the field
Q = {"H": 1, "C": 4, "N": 5, "O": 6, "F": 7}
ring = lambda top, bottom: [("C", 0, 1.40), ("C", 1.212, .70), ("C", 1.212, -.70), ("C", 0, -1.40), ("C", -1.212, -.70), ("C", -1.212, .70),
                            ("H", 2.155, 1.244), ("H", 2.155, -1.244), ("H", -2.155, -1.244), ("H", -2.155, 1.244)] + top + bottom
H = [("H", 0, -2.488)]; nitro = [("N", 0, 2.86), ("O", 1.085, 3.43), ("O", -1.085, 3.43)]; amino = [("N", 0, -2.77), ("H", .865, -3.28), ("H", -.865, -3.28)]
flat = lambda m: [(e, 0.0, y, z) for e, y, z in m]; s3 = 3**.5/2
M = {"p-nitroaniline": flat(ring(nitro, amino)), "nitrobenzene": flat(ring(nitro, H)), "benzonitrile": flat(ring([("C", 0, 2.84), ("N", 0, 4.00)], H)),
     "fluorobenzene": flat(ring([("F", 0, 2.75)], H)), "acetonitrile": [("N", 0, 0, 1.43), ("C", 0, 0, .27), ("C", 0, 0, -1.19)] + [("H", 1.025*a, 1.025*b, -1.565) for a, b in ((1, 0), (-.5, s3), (-.5, -s3))],
     "formaldehyde": flat([("O", 0, .68), ("C", 0, -.53), ("H", .935, -1.12), ("H", -.935, -1.12)]), "water": flat([("O", 0, -.066), ("H", .757, .521), ("H", -.757, .521)]),
     "ammonia": [("N", 0, 0, .12)] + [("H", .938*a, .938*b, -.27) for a, b in ((1, 0), (-.5, s3), (-.5, -s3))], "hydrogen_fluoride": [("F", 0, 0, .05), ("H", 0, 0, -.87)],
     "nitric_oxide": [("N", 0, 0, -.60), ("O", 0, 0, .55)]}
def write(name, mol, field, how):
    ext = [max(abs(a[i]) for a in mol) for i in (1, 2, 3)]; L = [round(2*x + 8, 1) for x in ext]; E = field/AU
    f = {"potential": f"    &EXTERNAL_POTENTIAL\n      FUNCTION ({-E:.10f})*(Z-ZC)\n      PARAMETERS ZC\n      VALUES [angstrom] {L[2]/2}\n    &END EXTERNAL_POTENTIAL\n",
         "efield": f"    &EFIELD\n      INTENSITY {abs(E):.10f}\n      POLARISATION 0 0 {-1 if E < 0 else 1}\n    &END EFIELD\n"}[how] if field else ""
    uks = "    MULTIPLICITY 2\n    UKS T\n" if name == "nitric_oxide" else ""
    kinds = "".join(f"    &KIND {e}\n      BASIS_SET cc-pVDZ-GTH-HF-q{Q[e]}\n      POTENTIAL GTH-HF-q{Q[e]}\n    &END KIND\n" for e in dict.fromkeys(a[0] for a in mol))
    xyz = "".join(f"      {e} {x + L[0]/2:.6f} {y + L[1]/2:.6f} {z + L[2]/2:.6f}\n" for e, x, y, z in mol)
    open(f"{OUT}/{name}_{how if field else 'none'}_{field:+.0f}.inp".replace("_none_+0", "_no_field"), "w").write(f"""&GLOBAL
  PRINT_LEVEL MEDIUM
  PROJECT {name}
  RUN_TYPE ENERGY_FORCE
&END GLOBAL
&FORCE_EVAL
  METHOD Quickstep
  &DFT
    BASIS_SET_FILE_NAME BASIS_ccGTH
    POTENTIAL_FILE_NAME HF_POTENTIALS
    SORT_BASIS EXP
{uks}{f}    &MGRID
      CUTOFF 300
      REL_CUTOFF 50
    &END MGRID
    &POISSON
      PERIODIC NONE
      POISSON_SOLVER MT
    &END POISSON
    &PRINT
      &MOMENTS
        FILENAME __STD_OUT__
        PERIODIC F
        REFERENCE COM
      &END MOMENTS
    &END PRINT
    &QS
      EPS_DEFAULT 1.0E-10
    &END QS
    &SCF
      EPS_SCF 1.0E-7
      MAX_SCF 60
      SCF_GUESS ATOMIC
      &OT
        MINIMIZER DIIS
        PRECONDITIONER FULL_ALL
      &END OT
    &END SCF
    &XC
      &HF
        FRACTION 1.0
        &SCREENING
          EPS_SCHWARZ 1.0E-9
        &END SCREENING
      &END HF
      &XC_FUNCTIONAL NONE
      &END XC_FUNCTIONAL
    &END XC
  &END DFT
  &PRINT
    &FORCES
      NDIGITS 8
    &END FORCES
  &END PRINT
  &SUBSYS
    &CELL
      ABC {L[0]} {L[1]} {L[2]}
      PERIODIC NONE
    &END CELL
    &COORD
{xyz}    &END COORD
{kinds}  &END SUBSYS
&END FORCE_EVAL
""")
for n, m in M.items():
    for F in ((-4, -2, 2, 4) if n == "p-nitroaniline" else (2,)):
        for how in ("potential", "efield"): write(n, m, F, how)
    write(n, m, 0, "none")
print(len(os.listdir(OUT)), "inputs")
