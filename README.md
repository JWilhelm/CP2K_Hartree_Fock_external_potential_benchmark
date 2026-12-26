# Hartree-Fock calculations with DFT%EXTERNAL_POTENTIAL in CP2K

Ten molecules in a uniform electric field along z. The field is given in two ways: as `DFT%EXTERNAL_POTENTIAL` with a function that is linear in z, and as `DFT%EFIELD` (reference). Hartree-Fock (`XC_FUNCTIONAL NONE`), basis sets cc-pVDZ-GTH-HF, pseudopotentials GTH-HF, no periodicity.

![Dipole moment of p-nitroaniline](p-nitroaniline.png)

- `inputs/`: `<molecule>_no_field.inp`, `<molecule>_potential_<field in V/nm>.inp`, `<molecule>_efield_<field in V/nm>.inp`
- `outputs/current_master/`, `outputs/pull_request/`: outputs of CP2K (compressed), current CP2K master (commit 7e4957a, 26 December 2026) without and with the change
- `scripts/`: `make_inputs.py` writes the inputs, `table.py` the table, `figure.py` the figure
- `table.txt`: z component of the dipole moments (Debye) and largest differences of the force components for all test cases

The set of ten molecules was chosen before the calculations; all of them are in the table.
