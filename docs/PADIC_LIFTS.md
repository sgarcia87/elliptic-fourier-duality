# Obstructions to p-adic lifts of elliptic Fourier duality

Working supplement, 5 December 2026; version 0.1.2. Research direction: Sergi Garcia Mecinas. Mathematical derivation, exact computation and review assisted by ChatGPT, Dot and Claude. The factorial lemniscatic classification and its obstruction certificate received independent AI-assisted review by Claude, including a separate Taylor recurrence and mutation tests. The literal-transform classification, the Dixon results and the normalization example below have internal AI-assisted review and exact reproduction, not that same independent audit. No human peer review, Lean formalization or bibliographic priority is claimed.

This supplement continues [DUALITY.md](DUALITY.md) and [PADIC_THETA.md](PADIC_THETA.md). It distinguishes two lift problems which are equivalent modulo p by Wilson's theorem but are not equivalent modulo higher powers. All congruences below concern the stated truncation and fixed coordinate, not arbitrary deformations.

## 1. Lemniscatic factorial reflection: exact classification

Let p=3 mod 4 be prime, p>=7, and let A_n=x^(n)(0) for x''=-2x^3, x(0)=0, x'(0)=1. Thus A_1=1, A_5=-12, A_9=3024; the other coefficients vanish outside n=1 mod 4.

Consider the factorial reflection

    n! A_j = kappa^n A_n mod p^r,  j=p-1-n,  1<=n<=p-2.     (R)

**Theorem 1.** A common scale satisfying (R) modulo p^2 exists exactly for p=7,11. Neither admits a lift modulo p^3; hence no admissible p>=7 admits (R) for r>=3. For p=3 the identity is degenerate, with kappa=1.

**Proof.** Degree 1 forces kappa=A_(p-2) in the coefficient ring. Applying (R) at n and j and substituting gives

    (n! j! - kappa^(p-1)) A_n = 0 mod p^r.

Since A_1 and A_5 are units for p>=7, both products must equal the same kappa^(p-1). Cancelling the unit (p-6)! yields

    P(p)=(p-2)(p-3)(p-4)(p-5) = 120 mod p^2,
    P(p)-120 = p^4-14p^3+71p^2-154p.

Thus p divides 154=2*7*11. For p=7 the only active indices are 1,5; for p=11 they are 1,5,9. With kappa=A_(p-2) all their congruences hold modulo p^2 (at p=11 kappa=-1 mod 121). Direct substitution into the degree-5 difference modulo p^3 gives 294=6*49 at p=7 and 363=3*121 at p=11. This proves sufficiency and the claimed failure at the third digit. QED.

The necessity argument uses only the unit condition for the two low coefficients and the stated common scale. It does not show that degree 5 alone always fails.

### A complementary-defect certificate

Fix the integer kappa=A_(p-2) and D_n=n! A_j-kappa^n A_n. The identity

    n! D_j + kappa^j D_n = (n!j!-kappa^(p-1)) A_n

gives, by using n=5 and n=p-2,

    120 D_(p-6) + kappa^(p-6) D_5 + 12 D_(p-2)
      = 12 (p-6)! (P(p)-120).                            (C)

All D_n are divisible by p by the characteristic-p theorem. Dividing by p, writing d_n=D_n/p mod p and using Wilson gives

    120 d_(p-6) + kappa^(p-6) d_5 + 12 d_(p-2)
      = -77/5 mod p.                                   (C1)

For p>=19 this is nonzero. Even if d_5 vanishes at some prime, another one of these complementary defects must be nonzero. A previous finite census through 30000 (1632 primes starting at 7) found no additional degree-5 exceptions, but that empirical statement is not a classification of d_5. The isolated vanishing of d_(p-2) at p=19319 was independently recomputed by Claude; it illustrates why one must distinguish the individual defects from the global theorem. The complete census was not independently recomputed by that audit.

## 2. Literal truncated Fourier operator: a different classification

For q=p^r, the linear operator

    F_q(f)(s) = [t^(p-1)] f(t) sum_(0<=n<p) (st)^n/n!

is well defined over Z/q, with truncation in both variables. We do not assume the characteristic-p convolution or differentiation identities lift. The literal identity F_q(x)(s)=x(k s) is equivalent to

    A_j = j! k^n A_n mod q,  j=p-1-n.                   (L)

**Theorem 2.** For lemniscatic p=3 mod 4, p>=7, the literal identity (L) holds with a common scale modulo p^2 exactly at p=11. No such prime admits it modulo p^3. At p=3 the literal identity is trivial with k=1.

**Proof.** Composing (L) in both directions gives (1-n!j! k^(p-1)) A_n=0. Degree 1 shows that k is a unit whenever the identity holds (or by the composed identity at n=1), and forces k=A_(p-2)/((p-2)!). Using n=1,5 again imposes P(p)=120 mod p^2, so only 7 and 11 are candidates.

At p=7, k=44 mod 49. The degree-5 equation has left side 1 and right side 15 modulo 49, excluding 7. At p=11, k=-1 mod 121 and the three active equations hold: at n=1,5,9 the two sides respectively equal 120,109,1 modulo 121. Finally P(11)-120=2904=24*11^2 is not divisible by 11^3, excluding a further lift. QED.

## 3. Symmetric factorial normalization is not sufficient

Set F=(p-2)! and H_n=sum_(i=1)^n 1/i, computed modulo p when multiplied by p. For n<p and j=p-1-n,

    n!j! = (-1)^n (p-1)! (1+p H_n) mod p^2,
    H_j = H_n mod p.

On the active support n=1 mod 4 define

    W_n = n! (1-p(H_n-1)/2) mod p^2.

Here W_1=1 and W_n W_j=F, since (p-2)! = -(p-1)!(1+p) mod p^2. The more flexible proposed equation

    W_n A_j = lambda k^(n-1) A_n

forces lambda=A_(p-2). Its closure condition is lambda^2 k^(p-3)=F. There is a unique k reducing to lambda modulo p satisfying closure: the initial equation holds modulo p and the derivative in k is a unit, since p does not divide p-3.

Nevertheless at p=19 the values modulo 361 are lambda=179, k=27, W_5=101, and

    W_5 A_13 = 217,    lambda k^4 A_5 = 160.

This exact discrepancy refutes this particular normalized lift, not every possible correction. It separates removal of the factorial double-reflection obstruction from the remaining coordinate-dependent defect.

## 4. Dixon: two independent scales do not save either lift

For an odd prime p=2 mod 3, let A_n and C_n be the derivative coefficients of the normalized Dixon pair x'=y^2, y'=-x^2, x(0)=0, y(0)=1. Here C_0=1, C_3=-2, C_6=40 and j=p-1-n.

**Theorem 3.** Neither the two factorial reflections nor the two literal truncated Fourier identities can both hold modulo p^2, even allowing independent scales alpha and beta. The statement excludes p=2, where the truncated identities are trivial. Failure modulo p^2 also excludes every higher-power lift of these forms.

For the factorial form write

    n! A_j = alpha^n C_n,
    j! C_n = (-1)^(j+1) beta^j A_j.

Composing gives n!j! C_n=(-1)^(n+1) alpha^n beta^j C_n. At n=0, C_0=1 forces beta to be a unit; at n=3, C_3=-2 forces alpha to be a unit. Dividing the composed identity by its n=0 version, using the harmonic formula in section 3, gives

    1+p H_n = (alpha/beta)^n mod p^2

at every index for which C_n is a unit. For p>=11, n=3 and n=6 are available and both coefficients are units. Squaring the n=3 equation and comparing with n=6 requires

    H_6-2 H_3 = -73/60 = 0 mod p.

The only candidate is 73, which is 1 mod 3. At p=5 the second factorial equation in degree j=1 forces beta=C_3=-2, while degree j=4 gives left and right sides 24 and 14 modulo 25. Thus no admissible odd prime passes.

For the literal form F_q(y)=x(beta s), F_q(x)=-y(-alpha s), the exact coefficient equations in the same complementary-index convention are

    C_n = n! beta^j A_j,
    A_j = (-1)^(n+1) j! alpha^n C_n.

The factorials here are n! in the first equation and j! in the second. Composing and dividing by the n=0 equation now gives 1+p H_n=(beta/alpha)^n at unit indices, leading to the same obstruction of 73. At p=5 the first literal identity forces beta=8 modulo 25 at j=1 (C_3=3! beta A_1); at j=4 it requires 1=16 modulo 25. QED.

## 5. Scope, reproduction and provenance

Theorems 1-3 are elementary algebraic obstructions for specific lifts. They do not rule out more general corrected operators, non-geometric coefficient weights, or a different formal coordinate. The single-degree classification of d_5 remains open. None of these results implies a global theta normal form, an automorphic lift or an RH claim.

Run from the repository root:

    sha256sum -c SHA256SUMS
    python verify_lifts.py

The new check uses ordinary Taylor recurrence modulo the requested prime power and converts to derivatives via n!. It does not use either reflection to generate the coefficients. Finite tests supplement the proofs: all admissible primes from 7 to 101 for the lemniscatic cases, the two third-digit checks, the normalized example, and 13 odd Dixon primes up to 101 with exhaustive search over each possible scale modulo p^2.

Theorem 1 and (C)-(C1) are based on the private global-obstruction notes and Claude's audit, which independently reproduced the original files, recomputed coefficients by Taylor recurrence through 3000 and at p=19319, and rejected seven mutation tests. The symmetric normalization and Dixon obstruction are based on Dot's subsequent private note; both of its numerical outputs were reproduced exactly. The literal Dixon factorial placement above corrects a transcription error in that note, whose code already used the correct placement. Theorem 2 is an additional derivation and check in this revision. The original private packages are not redistributed here. No claim is made that the entire p-adic theta supplement has received this audit. See [LICENSE.md](../LICENSE.md) and the bibliography in [DUALITY.md](DUALITY.md).
