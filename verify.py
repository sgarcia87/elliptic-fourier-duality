"""Finite exact checks for the truncated elliptic Fourier identities."""
from math import comb, isqrt


def prime(p):
    return p >= 2 and all(p % d for d in range(2, isqrt(p) + 1))


def mul(f, g, p):
    out = [0] * p
    for i, a in enumerate(f):
        if a:
            for j, b in enumerate(g[:p-i]):
                if b:
                    out[i+j] += a*b
    return [v % p for v in out]


def deriv(f, p):
    return [i*f[i] % p for i in range(1, p)] + [0]


def tables(p):
    f = [1] * p
    for i in range(1, p):
        f[i] = i*f[i-1] % p
    return f, [pow(v, -1, p) for v in f]


def fourier(f, inv, p):
    return [f[p-1-n]*inv[n] % p for n in range(p)]


def scale(f, a, p):
    return [v*pow(a, n, p) % p for n, v in enumerate(f)]


def lemniscatic(p):
    x = [0] * p
    x[1] = 1
    sq = [0] * p
    for n in range(p-2):
        sq[n] = sum(x[i]*x[n-i] for i in range(1, n, 4)) % p
        if (n+2) % 4 == 1:
            c = sum(x[i]*sq[n-i] for i in range(1, n+1, 4))
            x[n+2] = -2*c*pow((n+1)*(n+2), -1, p) % p
    m = (p-3)//4
    H = comb(2*m, m)*pow(4, -m, p) % p
    kappa = pow(H, -1, p)
    f, inv = tables(p)
    assert fourier(x, inv, p) == scale(x, kappa, p)
    assert deriv(deriv(x,p),p) == [-2*v % p for v in mul(x,mul(x,x,p),p)]
    A = [v*f[i] % p for i,v in enumerate(x)]
    assert A[p-2] == kappa
    assert all(f[n]*A[p-1-n] % p == pow(kappa,n,p)*A[n] % p for n in range(p))
    if p > 3:
        assert (-1)**m*comb(2*m+1,m) % p == H
    return p


def dixon(p):
    x, y = [0]*p, [0]*p
    y[0] = 1
    for n in range(p-1):
        a = pow(n+1,-1,p)
        x[n+1] = a*sum(y[i]*y[n-i] for i in range(n+1)) % p
        y[n+1] = -a*sum(x[i]*x[n-i] for i in range(n+1)) % p
    M = (p-2)//3
    B = comb(2*M,M) % p
    beta = pow(B,-1,p)
    f,inv = tables(p)
    assert deriv(x,p) == mul(y,y,p)
    assert deriv(y,p) == [-v % p for v in mul(x,x,p)]
    assert fourier(y,inv,p) == scale(x,beta,p)
    assert fourier(x,inv,p) == [-v % p for v in scale(y,-beta,p)]
    A, C = [v*w % p for v,w in zip(x,f)], [v*w % p for v,w in zip(y,f)]
    assert all(f[n]*C[p-1-n] % p == (-1)**(n+1)*pow(beta,n,p)*A[n] % p for n in range(p))
    assert all(f[n]*A[p-1-n] % p == pow(beta,n,p)*C[n] % p for n in range(p))
    if p > 3:
        assert (-1)**M*comb(2*M+1,M) % p == B
    return 2*p


if __name__ == '__main__':
    pl = [p for p in range(3,1000,4) if prime(p)]
    pd = [p for p in range(2,1000,3) if prime(p)]
    print('Lemniscatic:', len(pl), 'primes,', sum(map(lemniscatic,pl)), 'indices')
    print('Dixon:', len(pd), 'primes,', sum(map(dixon,pd)), 'coefficient comparisons')
    print('All checks passed.')
