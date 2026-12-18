"""Local arithmetic checks for Sections 1, 3 and 4. Run with Python and SymPy."""
from fractions import Fraction as F
from sympy import symbols, diff, expand

p, d, dd, a, b, v, t = symbols("p d dd a b v t", real=True)
psi = p + d*v*t + dd*v**2*t**2/2
T = psi**2*(a + b*t)**2
second = diff(T, t, 2).subs(t, 0)
square = 2*(p*b + 2*d*a*v)**2
rem = (2*p*dd - 6*d**2)*a**2*v**2
assert expand(second - square - rem) == 0
# Each of p,d,dd and active a has modulus at most one.
C = F(2+6, 2)
D = 2
assert 2*C == 8
# A_j is the l1 norm of the two signed gaps.
one = max(C, 2*C+D)
two = max(2*C, 4*C+2*D)
loss = 2*(one + two)
now = 12 - one
previous = 12*(loss + one)
tau = F(1, 10000)
assert (one, two, loss, now, previous) == (10, 20, 60, 2, 840)
assert now - tau*previous == F(479, 250) > 0
assert 1 + 37*tau/(1-tau) < 2
assert 12*(1+1+2)+1 == 49
print("Second derivative verified. Midpoint coefficient", now - tau*previous)

# Exact hat values. Check the local partition and affine identities,
# including the left and right neighbors at each interior knot.
def H(n,k,q):
    return max(0,1-abs(2**n*q-k))

cells = knots = 0
for n in range(2,11):
    N = 2**n
    for k in range(2, N):
        for frac in [F(0), F(3,11), F(1)]:
            q=(k+frac)/N
            l,r=H(n,k,q),H(n,k+1,q)
            assert l+r == 1 and (k*l+(k+1)*r)/N == q
            cells+=1
    for k in range(3,N+1):
        q=F(k,N)
        near=q-F(1,2*N)
        assert H(n,k-1,near) == N*(q-near)
        if k<N:
            near=q+F(1,2*N)
            assert H(n,k+1,near) == N*(near-q)
        knots+=1
print("Dyadic samples", cells, "one-sided knot checks", knots)
