"""Check the d=6 packet by exact rational Fourier moments and common masks."""
from fractions import Fraction as F
from itertools import product
from math import comb, prod

a = (1, 1, 2)
eps = F(1, 16)
assert sum(i*i for i in a) % 6 == 0

# Raw Weyls on the GHZ stabilizer have phase +1. Outside it the moment is zero.
def moment(r, b, x):
    u, v, z, w = (i % r for i in x)
    if u != v or (z+w) % r:
        return 0
    return F(1) if (z-b*u) % r == 0 else 1-eps

for r in (2, 3):
    labels = list(product(range(r), repeat=4))
    packets = []
    for b in (0, 1):
        sym = {x for x in labels if moment(r, b, x) == 1}
        assert sym == {(u,u,b*u%r,-b*u%r) for u in range(r)}
        assert max(moment(r,b,x) for x in labels if x not in sym) == 1-eps
        packets.append({x: prod(moment(r,b,[i*j for j in x]) for i in a)
                        for x in labels})
    assert packets[0] != packets[1]
    assert all(packets[0][x] == packets[1][x] for x in labels
               if (x[0],x[2]) == (0,0) or (x[1],x[3]) == (0,0))

# Compare independent flags conditional on the mask count to direct enumeration.
for shots in range(1, 7):
    a0 = (1-eps)**len(a)
    masks = list(product(range(4), repeat=shots))
    exact = sum((1-a0**m.count(3)/2)**2 for m in masks)/len(masks)
    folded = sum(comb(shots,k)*F(1,4)**k*F(3,4)**(shots-k)*(1-a0**k/2)**2
                 for k in range(shots+1))
    assert exact == folded
print("Both prime laws, all one-site moments and common-mask averages verified.")
