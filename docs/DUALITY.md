# Truncated Fourier duality and Cartier coefficients

Working note v0.1.0. Research direction: Sergi Garcia Mecinas. AI-assisted derivation and independent AI-assisted mathematical review. No claim of bibliographic priority, human peer review or Lean formalization.

## 1. The algebra and transform

For a prime p, write k=F_p and R=k[t]/(t^p). Put L(f)=[t^(p-1)]f and E(v)=sum_(j<p) v^j/j!. In the corresponding truncated rings define

    (f*g)(t)=L_u(f(u)g(t-u)),
    F(f)(s)=L_t(f(t)E(st)).

The transformation reverses ordinary polynomial coefficients and divides by j!: [s^j]F(f)=[t^(p-1-j)]f/j!. Wilson's theorem gives F^2(f)(s)=-f(-s). This is an algebraic Fourier transform for the infinitesimal additive group, not the ordinary complex discrete Fourier transform.

Translation by a second truncated variable preserves L, and E(s(t+u))=E(st)E(su) modulo s^p. Substitution in the double coefficient extraction proves F(f*g)=F(f)F(g). Differentiation gives F(tf)=F(f)' because t^p=0; F(f(-t))(s)=F(f)(-s).

If ell(b)=b+O(b^2) is an invertible formal coordinate, then

    L_u(f(u))=[b^(p-1)]f(ell(b))ell'(b).

It suffices to check f(u)=u^r: for r<p-1 the integrand is the derivative of ell^(r+1)/(r+1), whose top coefficient vanishes; for r=p-1 the top coefficient is 1. Derivation and substitution in all these identities are in the truncated rings.

## 2. Lemniscatic theorem

Let p=4m+3, including p=3. The normalized series x=sl(t)=sum A_n t^n/n! satisfies x''=-2x^3, x(0)=0, x'(0)=1. Its integer derivative coefficients vanish unless n=1 mod 4. Set

    h_j=binom(2j,j)/4^j, b_j=h_j/(4j+1) (0<=j<=m),
    H=h_m, kappa=1/H,
    ell(a)=sum_(j=0)^m b_j a^(4j+1),
    Y(a)=(1-a^4)^(1/2), Y(0)=1.

All denominators are invertible. In k[a]/(a^p), ell'=1/Y. Inverting ell compositionally defines x, with y=Y(x), x'=y and y'=-2x^3. Coefficient comparison in the differential equation identifies the original truncated series uniquely.

**Theorem.** F(x)(s)=x(kappa s). Equivalently, for 0<=n<p,

    n! A_(p-1-n)=kappa^n A_n.

In particular A_(p-2)=kappa and reflection preserves the set of coefficient zeros.

**Proof.** Write a=x(t), c=y(t), b=x(u), d=y(u). The subtraction formula in k[t,u]/(t^p,u^p) is

    x(t-u)=(ad-bc)/(1+a^2 b^2).

To verify it algebraically, put U=ad-bc, V=1+a^2 b^2, A=a^2, B=b^2. The derivative in u of U/V is -[2ab(A+B)+(1-AB)cd]/V^2, and U^2=(A+B)(1-AB)-2abcd. The sum of squares of the two numerators is V^4, since c^2=1-A^2 and d^2=1-B^2. Thus the quotient satisfies g'^2+g^4=1, and its derivative is a unit. It satisfies g''=-2g^3 with data (a,-c), which determines the truncated series uniquely.

Use u=ell(b) in the convolution. The term odd in b contributes zero, and the geometric expansion of the denominator gives

    (x*x)(t)=-c sum_(j=0)^m h_(m-j) a^(4j).

For Q(a)=ell(a)/Y(a), differentiation yields (1-a^4)Q'-2a^3 Q=1. The coefficients q_j of a^(4j+1) obey q_0=1 and (4j+1)q_j=(4j-1)q_(j-1). The reversed h-coefficients h_(m-j)/H obey this same recurrence, using 4m=-3 in k. Consequently

    x*x=-H t/x(t).

The quotient means the inverse of the unit x(t)/t, with its degree-0-mod-4 representative.

A second application of the subtraction formula and change of coordinate gives

    (x*x)*x=H a^3 sum_(j=0)^m b_(m-j) a^(4j).

The final term vanishes by a^p=0. For U(a)=ell(a)^2, differentiation gives (1-a^4)U''-2a^3 U'=2. Its coefficients u_j at a^(4j+2) satisfy u_0=1 and

    (4j+1)(4j+2)u_j=(4j-1)(4j-2)u_(j-1).

The reversed coefficients b_(m-j)/b_m satisfy the same recurrence. Since b_m=-H/2, the second convolution becomes

    (x*x)*x=-(H^2/2)t^2 x(t).

All denominators in these recurrences are units for the stated ranges, also covering m=0. Let R=F(x). Its constant term is zero by degree support. Its derivative at zero is

    L_t(t x(t))=[b^(p-1)] b ell(b)ell'(b)=-u_m/2=1/H.

Here the middle equality follows by differentiating ell(b)^2 and extracting its top coefficient. Fourier transformation of the triple convolution gives R''=-2 kappa^2 R^3. The initial data R(0)=0, R'(0)=kappa fix the truncated series, hence R=x(kappa s). Wilson's relation (p-1-n)! n!=(-1)^(n+1), together with the odd support of x, proves the factorial congruence. QED.

## 3. Dixon theorem

Let p=3M+2. The case p=2 is immediate from x=t,y=1; assume p>2 for the proof. The normalized Dixon series x=sm, y=cm obey

    x'=y^2, y'=-x^2, x(0)=0, y(0)=1, x^3+y^3=1.

Their integer derivative coefficients A_n,C_n are supported at n=1 mod 3 and n=0 mod 3 respectively. Put B=binom(2M,M), beta=B^(-1), and

    c(a)=(1-a^3)^(M+1),
    ell(a)=sum_(j=0)^M (-1)^j binom(M,j) a^(3j+1)/(3j+1).

Since 3(M+1)=p+1, the identities c^3=1-a^3 and ell'=c^(-2) hold modulo a^p. The inverse coordinate x=ell^(-1)(t), y=c(x) therefore satisfies the stated differential equations; the recurrence determines the original series.

**Theorem.** F(y)(s)=x(beta s) and F(x)(s)=-y(-beta s). Equivalently,

    n! C_(p-1-n)=(-1)^(n+1) beta^n A_n,
    n! A_(p-1-n)=beta^n C_n.

**Proof.** Write a=x(t), c=y(t), b=x(u), d=y(u), and set

    V=1-c^3 b^3,
    P=ad-bc^2 d^2-a^2 b^2 c,
    Q=cd^2+a^2 b-ab^2 c^2 d.

Then x(t-u)=P/V, y(t-u)=Q/V. For an explicit algebraic check let D=d^2 partial_b-b^2 partial_d and I=(a^3+c^3-1)+c^3(b^3+d^3-1). Direct expansion gives

    D(P)V-P D(V)+Q^2=b^2(a-2bc^2d)I,
    D(Q)V-Q D(V)-P^2=-b^2 c(ab^2c-2d)I.

Since I=0 and V is a unit, the quotients satisfy the differential system for t-u and have the correct data at u=0. Uniqueness proves the subtraction formulas. In particular x(-t)=-x(t)/y(t) and y(-t)=1/y(t).

The change of coordinate u=ell(b) in the convolution, with p-1=3M+1, leaves only the terms of degree 1 mod 3 in b. Expanding V^(-1) gives

    x*x=a S(c^3), y*y=a^2 S(c^3),
    g_j=(-1)^j binom(2M+1,j)=(1/3)_j/j!,
    S(z)=sum_(j=0)^M g_(M-j) z^j.

Here all coefficients are in k; (a)_j denotes the rising factorial. The constant of S is B, by the binomial identity and p=3M+2. Its consecutive coefficients satisfy (3j+1)s_j=(3j-1)s_(j-1), so

    3z(1-z)S'(z)+(1-2z)S(z)=B.

The leading coefficient in this identity vanishes at degree M+1 because 3M+2=p. Substituting z=c(a)^3=1-a^3 and differentiating shows that a c(a) S(c(a)^3) has derivative -B/c(a)^2=-B ell'(a). Both expressions vanish at a=0, so a c(a) S(c(a)^3)=-B ell(a). This yields the exact convolutions

    x*x=-B t y(-t), y*y=B t x(-t).

The change of coordinate gives F(x)(0)=[b^(p-1)] b ell'(b)=-1; F(y)(0)=0 by degree support. Put R=F(y) and U=F(x). Transforming the convolution identities gives U(s)^2=B R'(-s), R(s)^2=-B U'(-s). With Z(s)=-U(-s), the equations become R'=beta Z^2, Z'=-beta R^2 with data (0,1). Uniqueness implies (R,Z)=(x(beta s),y(beta s)). Wilson's identity gives the coefficient version. QED.

## 4. Cartier interpretation

For p>3, work on the smooth projective models of y^2=1-x^4 and x^3+y^3=1. For a separating coordinate x, Cartier sends (sum_(j=0)^(p-1) f_j^p x^j)dx to f_(p-1)dx. In particular C(g^p omega)=g C(omega); over F_p one extracts the coefficients in degrees congruent to p-1 modulo p.

In the lemniscatic model define omega_L=dx/y and eta_L=x^2 dx/y. The first is holomorphic; the second has double poles with zero residues at infinity. For p=4m+3,

    omega_L=(1-x^4)^((p-1)/2)dx/y^p,
    eta_L=x^2(1-x^4)^((p-1)/2)dx/y^p.

The first numerator has no term of degree p-1. The second has coefficient (-1)^m binom(2m+1,m)=binom(2m,m)/4^m at that degree and no other term of degree p-1 mod p. Hence C(omega_L)=0, C(eta_L)=H omega_L=kappa^(-1) omega_L.

In the Dixon model define omega_D=dx/y^2 and eta_D=x dx/y. Again the first is holomorphic and the second has double poles with zero residues at infinity. For p=3M+2,

    omega_D=(1-x^3)^M dx/y^p,
    eta_D=x(1-x^3)^(2M+1)dx/y^(2p).

The first has degree p-2; the only contributing coefficient in the second is (-1)^M binom(2M+1,M)=B at degree p-1. Thus C(omega_D)=0, C(eta_D)=B omega_D=beta^(-1) omega_D.

The same extraction in the local parameter t identifies H=[t^(p-1)]x(t)^2 and B=[t^(p-1)]x(t)y(t), respectively. The rational-differential identities explain the normalization constants; they do not prove the full Fourier identities without the convolution argument. Cartier is zero on holomorphic differentials in the supersingular cases. The matrix on the specified two rational differentials is not a claimed identification with an arbitrary de Rham basis.

For the ordinary congruence classes the corresponding holomorphic Cartier coefficient is nonzero and the indicated off-diagonal coefficient is zero. No universal duality for all elliptic curves or lift modulo p^2 follows. The proof uses the particular addition laws and normalizations.

## 5. References and status

- A. C. Dixon, *On the doubly periodic functions arising out of the curve x^3+y^3-3 alpha xy=1*, Q. J. Pure Appl. Math. 24 (1890), 167–233.
- E. van Fossen Conrad and P. Flajolet, *The Fermat cubic, elliptic functions, continued fractions, and a combinatorial excursion*, Sém. Lothar. Combin. 54 (2006), B54g, https://arxiv.org/abs/math/0507268.
- L. Carlitz, *Congruence Properties of Special Elliptic Functions* (1954); *Some Arithmetic Properties of the Lemniscate Coefficients* (1960), https://doi.org/10.1002/mana.19600220312; *The Coefficients of the Lemniscate Function* (1962), https://doi.org/10.1090/S0025-5718-1962-0152678-2.
- J. D. Achter and E. W. Howe, *Hasse–Witt and Cartier–Manin matrices: A warning and a request*, https://www.math.colostate.edu/~achter/math/hwcm0618.pdf.
- I. Bouw and S. Wewers, Arizona Winter School lecture notes (2012), Section 5.2.

The lemniscatic and Dixon proofs and Cartier coefficient calculation received independent AI-assisted review. The references are antecedents, not a complete priority search; the Carlitz papers require fuller comparison. Finite tests complement the algebraic proof and do not replace it.
