"""Exact finite checks for docs/PADIC_LIFTS.md (Python 3.8+, stdlib only)."""
from fractions import Fraction
from math import factorial, isqrt


def prime(p):
    return p >= 2 and all(p % d for d in range(2, isqrt(p) + 1))


def tables(p, q):
    f = [factorial(n) % q for n in range(p)]
    h = [0]
    for n in range(1, p):
        h.append((h[-1] + pow(n, -1, q)) % q)
    return f, h


def lemniscatic(p, q):
    # Ordinary Taylor recursion from x''=-2x^3, followed by multiplication by n!.
    a = [0, 1]
    for n in range(p - 2):
        c = sum(a[i] * a[j] * a[n-i-j] for i in range(n+1)
                for j in range(n-i+1)) % q
        a.append(-2*c*pow((n+1)*(n+2), -1, q) % q)
    return [v*factorial(n) % q for n, v in enumerate(a)]


def dixon(p, q):
    # Ordinary Taylor recursion, not a reflection identity or Leibniz recurrence.
    a, c = [0], [1]
    for n in range(p-1):
        aa = sum(a[i]*a[n-i] for i in range(n+1))
        cc = sum(c[i]*c[n-i] for i in range(n+1))
        inv = pow(n+1, -1, q)
        a.append(cc*inv % q)
        c.append(-aa*inv % q)
    return ([v*factorial(n) % q for n, v in enumerate(a)],
            [v*factorial(n) % q for n, v in enumerate(c)])


def check():
    L, literal = [], []
    for p in (p for p in range(7, 102, 4) if prime(p)):
        q = p**2
        a = lemniscatic(p, q)
        f, h = tables(p, q)
        lam = a[p-2]
        d = [(f[n]*a[p-1-n]-pow(lam,n,q)*a[n]) % q for n in range(p)]
        assert all(v % p == 0 for v in d)
        assert (not any(d)) == (p in (7,11))
        assert (120*(d[p-6]//p)+pow(lam,p-6,p)*(d[5]//p)+12*(d[p-2]//p)+77*pow(5,-1,p)) % p == 0
        if not any(d):
            L.append(p)
        k = lam*pow(f[p-2],-1,q) % q
        dl = [(a[p-1-n]-f[p-1-n]*pow(k,n,q)*a[n]) % q for n in range(p)]
        assert all(v % p == 0 for v in dl)
        assert (not any(dl)) == (p == 11)
        if not any(dl):
            literal.append(p)
        if p == 7:
            assert (k, a[1], f[1]*pow(k,5,q)*a[5] % q) == (44,1,15)
        # Symmetrized factorials with endpoint-fixed prefactor and scale.
        w = [f[n]*(1-p*pow(2,-1,q)*(h[n]-1)) % q for n in range(p)]
        F = f[p-2]
        ks = [t for t in range(lam%p,q,p) if (lam*lam*pow(t,p-3,q)-F) % q == 0]
        assert len(ks) == 1
        k = ks[0]
        assert all(w[n]*w[p-1-n] % q == F for n in range(1,p-1,4))
        if p == 19:
            assert (lam,k,w[5],w[5]*a[p-6]%q,lam*pow(k,4,q)*a[5]%q) == (179,27,101,217,160)
    for p, r in [(7,294),(11,363)]:
        q = p**3
        a = lemniscatic(p,q)
        assert (120*a[p-6]-pow(a[p-2],5,q)*a[5]) % q == r
    assert (9*8*7*6-120) == 24*11**2
    count = 0
    for p in (p for p in range(5,102,6) if prime(p)):
        q = p**2
        a,c = dixon(p,q)
        f,h = tables(p,q)
        assert c[3] % q == -2 % q
        if p >= 11:
            assert c[6] % q == 40 % q
            assert (h[6]-2*h[3]) % p != 0
        else:
            assert (f[4], -pow(c[3],4,q)*a[4]%q) == (24,14)
            b = c[3]*pow(f[3],-1,q)%q
            assert (b,c[0],pow(b,4,q)*a[4]%q) == (8,1,16)
        # Search independently for each scale, with no assumed relation between them.
        fa = fb = la = lb = False
        for k in range(q):
            fa |= all((f[n]*a[p-1-n]-pow(k,n,q)*c[n])%q == 0 for n in range(p))
            fb |= all((f[n]*c[p-1-n]-(-1)**(n+1)*pow(k,n,q)*a[n])%q == 0 for n in range(p))
            la |= all((a[p-1-n]-(-1)**(n+1)*f[p-1-n]*pow(k,n,q)*c[n])%q == 0 for n in range(p))
            lb |= all((c[p-1-n]-f[p-1-n]*pow(k,n,q)*a[n])%q == 0 for n in range(p))
        assert not (fa and fb) and not (la and lb)
        count += 1
    H = lambda n: sum(Fraction(1,i) for i in range(1,n+1))
    assert H(6)-2*H(3) == -Fraction(73,60)
    print('Lemniscatic factorial lifts mod p^2:', L)
    print('Lemniscatic literal Fourier lifts mod p^2:', literal)
    print('Dixon: both lifts excluded for', count, 'test primes')
    print('All exact controls passed. Finite tests supplement the proofs.')


if __name__ == '__main__':
    check()
