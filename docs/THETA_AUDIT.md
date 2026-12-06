# Audit and reproduction status — theta consolidation v0.1.5

6 December 2026. The public [consolidated manuscript](THETA_CONSOLIDATED.md) is a working mathematical proof, not a claim of human refereeing or Lean formalization.

## Evidence ledger

| Result | Evidence | Review boundary |
|---|---|---|
| Original-coordinate coefficient formula and support counts | Dot's minimal-monomial calculation, independent differential-product derivation and Claude's second audit: 22-prime comparison, two formulas and six mutation tests | Necessity checked locally; that second audit expressly did not certify the full sufficiency/minimality proof for arbitrary ramified coefficients |
| All-order unrestricted classification | Exact Artin–Hasse chain argument and coefficient/tail inequalities in sections 2–4 | Claude independently reconstructed the base defect from the ODE in (p,d)=(7,4),(11,4),(11,6), verified the ghost-factorization device and rejected five mutations; not a line-by-line external audit of all tail inequalities |
| Explicit optimal time parameter | Dot's coefficient proof including indices divisible by p; independent product recurrence, 33 pairs / 6900 coefficients / 132 invisible positions | General proof included in section 5; independent finite checks are not a formal proof |
| Sharp precision, including unrestricted family | Dot's lifted-coordinate construction, 21 test cases, exact modular replay | All-order argument included in section 6; new precision package still needs independent external audit |
| Benchmarks of IA_m | See separate IA_m repository documentation | Not evidence for the theta theorems |

The two newly published programs below are byte-identical to their source in the privately supplied packages. The original private ZIPs and full audit bundles are preserved by the researcher; they are not redistributed here.

## Exact source and output checks

- verify_coordinates.py: SHA-256 7877c923aa2b361a677f53fd135882dbeef4bf7e68cb671efb93d4c36400837e. Source: the original/verify.py within Claude's audit of the unrestricted-coordinate note.
- verify_theta_precision.py: SHA-256 39c3ac3045a3dd89c1843809f9bff27a229034aa922a1866d27c0efecf9ee2d4. Source: Dot's precision note.

Both scripts were rerun in a separate extraction in the consolidation session; standard output was byte-identical to the supplied resultados.json. On Python versions producing the same JSON serialization, the following commands reproduce those hashes:

    python verify_coordinates.py > coordinates.json
    python verify_theta_precision.py > precision.json
    sha256sum coordinates.json precision.json

Expected output SHA-256:

    dd692804f3945b42c68c7bdab9c8c77579c4fe1fcfb52a4857b6f8f5df328e2c  coordinates.json
    0e3d1d1fed96946ee7717e3a5c65c1b7cf87458ce5eec635eea468afbd599051  precision.json

Coordinate results: 24 constructed profiles, 23 finite correction trials, 37,499 Artin–Hasse coefficients, 836 detected omission mutations of which 92 appear beyond N, ten undetected within the finite cutoff. The p=7 degree-two-only test has 41 failures at degree 14 and seven at 686. The precision script checks three targets per seven pairs and includes the direct p=23,d=6,q=529 recomposition through degree 1585.

The independent Claude scripts were also replayed, including all five mutations. The current consolidation checked 44 outer/nested-original manifest entries in the three received ZIPs before following further nested manifests; nested entries repeat materials, so these are integrity checks rather than a count of distinct results. The model weights for the separate IA_m benchmark were not available, and model inference was not rerun.

## Before journal submission

1. Obtain independent expert review or a compiled formal proof of every valuation inequality and the necessity/sufficiency over K, including 2p, p^2 and N.
2. Independently arbitrate the strict-coordinate lifting arguments for the precision thresholds and their symmetry restrictions.
3. Compare the precise optimal-support problem with the ramified Witt-vector and normalized CM theta literature, not just the general Artin–Hasse integrality theorem. Review the classical sigma and height-two formal group normalizations.
4. Freeze a release after any corrections. No bibliographic priority, general curve invariant, general CM normalization or RH claim is presently made.

Historical supplements and citation metadata remain versioned in the repository. No existing license or earlier theorem has been overwritten.
