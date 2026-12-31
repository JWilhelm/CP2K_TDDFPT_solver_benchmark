# TDDFPT solver of CP2K: before and after

Inputs, outputs and timings for the CP2K pull request on the iterative solver of TDDFPT (section `PROPERTIES%TDDFPT`).
"Before" is cp2k/cp2k#7568, on which the pull request builds; "after" is this version with the pull request.

| Folder or file | Content |
|---|---|
| `uracil_all_excitations/` | Uracil, PBE, SZV-MOLOPT-GTH: all 315 singlet excitations, 1 node |
| `uracil_100_excitations/` | Uracil, PBE0 with RI-RS exchange, aug-TZVP-MOLOPT-GTH tier 2: 100 excitations, 1 and 4 nodes |
| `uracil_400_excitations/` | As the row above with 400 excitations, 1 node |
| `32_water_40_excitations/` | 32 H₂O molecules, PBE, aug-TZVP-MOLOPT-GTH tier 2: 40 excitations, 1 and 4 nodes |
| `uracil_10_excitations_16_cores/` | Uracil, PBE0 with RI-RS exchange, 10 excitations: three runs before and after on 16 cores, one at a time on the node |
| `uracil_restart_KERNEL_NONE/` | Uracil, PBE, SZV-MOLOPT-GTH: 1 and 5 excitations with `KERNEL NONE`, with the restart file of `KERNEL FULL` and without restart file, 6 MPI ranks x 1 thread |
| `uracil_GW_energies_1_excitation/` | Uracil with `DO_BSE_GW_ONLY` and `NSTATES 1`, 1 node: lowest excitation 9.142 eV before, 9.010 eV after |
| `uracil_BSE_10_excitations/` | Uracil with `DO_BSE`, 10 excitations, 1 node; `gw_preconditioner.out`: a tested, not used variant with GW energies in the preconditioner (14 instead of 11 iterations) |
| `regtest_ten_runs/` | Ten runs of the new regtest `h2o_all_excitations.inp`, 2 MPI ranks x 2 threads |
| `ri_rs_benchmark_set.txt` | All 90 tests of the [RI-RS benchmark set](https://github.com/JWilhelm/CP2K_RI_RS_benchmark_set), before and after, 1 node: time, memory and verdict of its script `compare.py` |
| `uracil.png`, `make_figure.py` | Run times of uracil |
| `uracil.xyz`, `h2o_32.xyz` | Geometries |

`TDA` is the Tamm-Dancoff approximation, `ABBA` is full TDDFT (`TAMM_DANCOFF_OR_ABBA ABBA`).

All runs: Noctua 2 (2 x AMD EPYC 7763, 128 cores per node), 16 MPI ranks x 8 OpenMP threads per node, if the table does not say otherwise; the runs on 16 cores have 16 MPI ranks x 1 thread.
The runs with 100 and 400 excitations, with all excitations, of water and on 16 cores were made with earlier states of the pull request. Later only the restart with a diagonal matrix, the initial guess with GW energies, a routine name, comments and the new regtest were changed; these runs use none of this.

Panel (c) of the figure shows the time of the routine `tddfpt_davidson_solver` or `ABBA_davidson_solver` minus the time of `fhxc_kernel`, which calculates the Hartree and exchange-correlation kernel on the real-space grid and is not changed.

Uracil with all excitations uses a small basis set, so that all excitations can be calculated; the energies are not converged with the basis set.

Paths and user names in the outputs are replaced by placeholders.

## RI-RS benchmark set

- The total time of the 88 tests with two complete runs is the same: 16436 s before and 16440 s after.
- `RPA_forces_Mg_metal_QZ-RPA_k4` and `RPA_forces_Li_UKS_metal_QZ-RPA_k8` are listed as FAIL because their first runs, before and after, reached the time limit of 1200 s. Repeated with a longer limit: Mg 1199 s before and 1195 s after, Li 1381 s before and 1391 s after, with the same energies.
- `GW_GaAs_aug-DZVP_k6` is listed as FAIL because of its memory. Three runs of each version used 32 to 36 GB before and 35 to 36 GB after; the pull request does not change this method.
- The three TDDFT tests were run with `TAMM_DANCOFF_OR_ABBA ABBA`, because the keyword `TAMM_DANCOFF` of their inputs no longer exists.
