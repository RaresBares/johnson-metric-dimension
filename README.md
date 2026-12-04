# The Metric Dimension of the Johnson Graph J(2k,k) Is Not Always k+1

**Author:** Rares Sahleanu, ETH Zurich (<rsahleanu@ethz.ch>)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24832035.svg)](https://doi.org/10.5281/zenodo.24832035)

This repository contains a short paper, its LaTeX source, and all programs and data needed to check the result.

**Paper:** [`paper.pdf`](paper.pdf)

## Summary

A set of vertices of a graph is *resolving* if every vertex is identified by its distances to the
vertices in the set. The *metric dimension* is the smallest size of a resolving set.

Bailey, Cáceres, Garijo, González, Márquez, Meagher and Puertas conjectured that the metric dimension
of the Johnson graph J(2k,k) equals k+1
("Resolving sets for Johnson and Kneser graphs", *European J. Combin.* 34 (2013), 736–751,
[arXiv:1203.2660](https://arxiv.org/abs/1203.2660)).

**Result.** The conjecture is false for k = 15: the 15 sets in
[`code/J30_15_resolving_set.txt`](code/J30_15_resolving_set.txt) form a resolving set of J(30,15),
whereas the conjecture predicts that 16 sets are needed.

## Contents

| Path | Description |
|------|-------------|
| `paper.pdf` | The paper |
| `paper/` | LaTeX source of the paper (`paper.tex`, `src/`, `macros/`, `bib/`) |
| `code/J30_15_resolving_set.txt` | The 15 sets (first line: `n k r`) |
| `code/verify_bruteforce.c` | Check 1: direct enumeration of all 155,117,520 vertices of J(30,15) |
| `code/verify_mitm.py` | Check 2: independent meet-in-the-middle check of the matrix condition (needs `numpy`) |
| `code/verify_certificate.py`, `code/lind3_d16.json` | Check 3: algebraic certificate (Python standard library only) |
| `code/small_exact.c` | Exhaustive search for small k (`./small_exact k r`, k ≤ 5) |
| `CITATION.cff`, `.zenodo.json` | Citation and archive metadata |

## How to reproduce the result

All commands are run inside the `code/` directory.

```bash
cd code
```

Check 1 (a few seconds, about 2.5 GB of memory):

```bash
cc -O2 -o verify_bruteforce verify_bruteforce.c && ./verify_bruteforce J30_15_resolving_set.txt
```

Check 2 (less than one minute, needs `numpy`):

```bash
python3 verify_mitm.py J30_15_resolving_set.txt
```

Check 3 (less than one second):

```bash
python3 verify_certificate.py lind3_d16.json J30_15_resolving_set.txt
```

Small cases (prints whether J(2k,k) has a resolving set of size r; here k = 5, r = 5):

```bash
cc -O2 -o small_exact small_exact.c && ./small_exact 5 5
```

Each check prints a line that starts with `RESULT:` or `CERTIFICATE OK`.

## How to build the paper

A LaTeX installation with `latexmk` and the `IEEEtran` class is required.

```bash
make
```

## How to cite

Please cite the paper. It is archived on Zenodo. The DOI [10.5281/zenodo.24832035](https://doi.org/10.5281/zenodo.24832035)
always points to the latest version; version 1.0.0 has the DOI [10.5281/zenodo.24832036](https://doi.org/10.5281/zenodo.24832036).

```bibtex
@misc{sahleanu2026johnson,
  author    = {Sahleanu, Rares},
  title     = {The Metric Dimension of the {J}ohnson Graph {$J(2k,k)$} Is Not Always {$k+1$}},
  year      = {2026},
  publisher = {Zenodo},
  doi       = {10.5281/zenodo.24832035},
  url       = {https://doi.org/10.5281/zenodo.24832035}
}
```

Machine-readable citation data is in [`CITATION.cff`](CITATION.cff).

## License

- Paper (text, PDF and LaTeX source in `paper/`): [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/)
- Programs and data in `code/`: MIT License, see [`LICENSE`](LICENSE)
