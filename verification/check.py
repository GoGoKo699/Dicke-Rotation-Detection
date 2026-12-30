from math import comb
from fractions import Fraction as F

for k in (8, 16, 32, 64):
    n = k**3
    s = (n-k)//2
    # Hypergeometric law on the missing spins, using the initial count.
    p = [F(0)]*(2*k+3)
    for i in range(-k//2,k//2+1):
        for l in range(k+1):
            m = i+k//2-l
            p[k+1+m] += F(comb(n//2+i,l)*comb(n//2-i,k-l),
                           (k+1)*comb(n,k))
    assert p == p[::-1] and sum(p)==1
    f = 0
    for j,(a,b) in enumerate(zip(p,p[1:])):
        m=j-k-1
        f += (s-m)*(s+m+1)*(a-b)**2/(a+b)
    value=float(f)*k**1.5/n**2
    assert .35 < value < .46
    print(k, round(value, 6))
