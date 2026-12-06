# Fourier duality of elliptic functions in finite characteristic

> **Research reorganization — 6 December 2026.** The active home of the ramified theta correction manuscript, coordinate classification, and sharp observability thresholds is now [padic-theta-observability](https://github.com/sgarcia87/padic-theta-observability). The complete v0.1.6 manuscript and checkers were transferred without changing their mathematical content; see [the migration commit](https://github.com/sgarcia87/padic-theta-observability/tree/b01a35a062d8df8b60af1aa52ee6f5c267b7d11f). This repository retains the original Fourier and p-adic reflection-lift results and all previously cited theta materials as a historical snapshot. Further theta updates belong in the dedicated repository. No existing citations or licenses change.

**Working research note v0.1.6 · 6 December 2026**

This repository studies exact Fourier identities for the truncated power series of the lemniscatic and Dixon elliptic functions over finite fields. It contains two algebraic theorems, their coefficient congruences, and an interpretation of their scaling constants by the Cartier operator.

- [Mathematical statements and proofs](docs/DUALITY.md)
- [Exact finite verification](verify.py)
- [Citation metadata](CITATION.cff)

## Results

For p=4m+3 prime, let x be the truncated lemniscatic series, normalized by x''=-2x^3, x(0)=0, x'(0)=1. The truncated Fourier transform satisfies F(x)(s)=x(kappa s), where kappa=4^m/binom(2m,m) modulo p.

For p=3M+2 prime, let x=sm and y=cm be the truncated Dixon series, normalized by x'=y^2, y'=-x^2, x(0)=0, y(0)=1. With beta=1/binom(2M,M) modulo p, the identities are F(y)(s)=x(beta s) and F(x)(s)=-y(-beta s).

For p>3 in the corresponding supersingular classes, the inverses of these scaling constants are coefficients of the Cartier operator on specified rational differentials. The scale depends on the normalization.

The proofs and the Cartier calculation received independent AI-assisted mathematical review. This is not human peer review or formal verification. The original results above are in characteristic p, not claims modulo p^2 or for arbitrary supersingular curves. Classical antecedents are listed in the note; bibliographic priority remains open.

## p-adic theta supplement (l1–l3)

[Formal multiplication, Cartier residues and local theta kernels](docs/PADIC_THETA.md) gives an explicit mod-p² reflection defect, a height-two derivative bound, the first nonintegral theta coefficient, an infinite tower of Cartier residues, a classical-type parity cancellation and the scaled logarithmic derivative. It includes counterexamples to finite polynomial corrections and to corrections supported only on pure odd powers of p. **Internal AI-assisted mathematical review and exact reproduction only; no independent external audit for this supplement.** No new RH proof, automorphic lift or complete coefficient normal form is claimed. Bibliographic priority remains open.

## p-adic lift obstructions (v0.1.2)

[Obstructions to p-adic lifts](docs/PADIC_LIFTS.md) distinguishes the factorial derivative reflection from the literal truncated Fourier operator modulo higher prime powers.

- Lemniscatic factorial reflection: exactly p=7,11 lift modulo p²; neither lifts modulo p³. The three-index obstruction certificate and the classification received independent AI-assisted review by Claude.
- Literal lemniscatic Fourier identity: only p=11 lifts modulo p² among p>=7, and none modulo p³.
- Dixon: neither pair of identities lifts modulo p² at any admissible odd prime, even with separate scales.
- Symmetric factorial normalization removes the double-reflection incompatibility but leaves a nonzero defect at p=19.

The latter results have internal AI-assisted review and exact reproduction, not the independent audit of the first theorem. The single degree-5 exception problem remains open. No priority claim or human peer review is implied.

## Hidden Frobenius block and finite theta normalization (v0.1.3)

[Hidden Frobenius blocks and a finite theta normalization](docs/THETA_DWORK.md) proves the first mixed block invisible to the ordinary derivatives of the unscaled residue pJ occurs at degree 4p. The finite Frobenius congruence gives a Dieudonne-Dwork normalization integral through degree p²−1, with exact first unscaled failure at p²+3. Removing the hidden block destroys the required cancellation. The new note is an AI-assisted working result, with exact reproduction and a further rational coefficient check; independent external audit and priority review remain pending. It is not a general CM theta normal form or an RH claim.

## Optimal ramified theta corrections (v0.1.4)

[Optimal polynomial corrections for ramified local theta models](docs/THETA_OPTIMAL.md) gives simultaneous minimum degree and support for the fixed family with even d>=4, p>d and p=-1 mod d. The degree is (p+1)(p+1-d/2), including p²−1 in the lemniscatic case and p²−p−2 in the equianharmonic case. A short differential-product recurrence determines the additional Frobenius mismatch count. The proof uses classical Artin-Hasse factors and establishes integrality at every order, not just at the tested truncations. The particular d=6 function is identified locally with the normalized square root of sigma(t;0,4)/L_6^(-1)(t). Higher d are formal models, not necessarily elliptic functions. See the new verifier for the 19 model/prime cases and the census of 1632 lemniscatic primes. Independent external audit and bibliographic priority are pending; no claim about arbitrary coordinate changes, a general CM kernel or RH.

## Consolidated coordinate and observability theory (v0.1.6)

**[Optimal coordinates and finite observability of ramified local theta corrections](docs/THETA_CONSOLIDATED.md)** is the current unified manuscript for the correction problem. It supersedes the fixed-coordinate discussion in THETA_OPTIMAL.md for this purpose, retaining the earlier note and its verifier for provenance. For every strict integral parameter, the support S of a finite Frobenius defect gives the minimum monomial count |S| and the minimum degree max({n in S: p does not divide n} union {2p if active}). The truncated classical time integral constructs the absolute optimum (p+1,1). The same manuscript proves the sharp precision thresholds for logarithmic and differential observations, with and without symmetry. For p=23,d=6 the original degree 504 becomes 24 in the adapted coordinate; the unrestricted maximum is 551.

The new sections 4.4–4.5 classify all jointly optimal correction supports (one position per active chain, with exactly 2^r supports for r optional high positions) and give two repairs of the exceptional 2p chain. In the p=23 example with six active indices there are eight optimal supports. The p=7 example proves the exact late failure at 686 with valuation -34; the two-term coordinate change removes the exceptional defect instead of relocating it. Two new verifiers check 77 support choices in 28 profiles and 14 repair profiles. Honda's 1972 formal-group paper is explicitly credited as classical background for the time integral.

The all-order Artin–Hasse argument and lifting proof are supplied as working mathematics. [Audit status](docs/THETA_AUDIT.md) distinguishes independent AI-assisted reconstruction of the central device and finite reproduction from the pending full human/formal review. The references include ramified Witt-vector theory and normalized CM theta functions; the priority search remains incomplete. No general curve invariant or RH claim.

## Reproduction

Run Python 3.8 or later, without optimization of assertions:

    sha256sum -c SHA256SUMS
    python verify.py
    python verify_padic.py
    python verify_lifts.py
    python verify_theta_dwork.py
    python verify_optimal.py
    python verify_coordinates.py
    python verify_theta_precision.py
    python checks/theta_supports/verify_supports.py
    python checks/theta_supports/verify_repair.py

The finite check uses exact modular arithmetic and the differential-equation recurrences rather than the reflection identities. It tests 87 primes in each family below 1000, giving 39,497 lemniscatic indices and 78,912 Dixon coefficient comparisons. The universal proof is in the note.

Research direction: Sergi Garcia Mecinas. Mathematical derivations, computations and review assisted by ChatGPT and Claude.

## Copyright and reuse

**All rights reserved.** See [LICENSE.md](LICENSE.md) for the rights notice and applicable exceptions. Academic citation is welcome.
