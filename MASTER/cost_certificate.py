"""Outward-rounded check of the angular constants in PRODUCT_SAMPLING_BY_ROTATION.md."""
from math import factorial

Q = 10**18


class I:
    def __init__(self, a, b):
        assert a <= b
        self.lo = a
        self.hi = b

    def __neg__(self):
        return I(-self.hi, -self.lo)

    def __add__(self, b):
        b = as_interval(b)
        return I(self.lo + b.lo, self.hi + b.hi)

    def __sub__(self, b):
        return self + (-b)

    def __mul__(self, b):
        b = as_interval(b)
        s = [x * y for x in (self.lo, self.hi) for y in (b.lo, b.hi)]
        return I(min(s) // Q, -((-max(s)) // Q))

    def __truediv__(self, b):
        b = as_interval(b)
        assert 0 < b.lo
        s = [(x * Q, y) for x in (self.lo, self.hi) for y in (b.lo, b.hi)]
        return I(min(x // y for x, y in s), max(-((-x) // y) for x, y in s))

    def square(self):
        return self * self

    __radd__ = __add__
    __rmul__ = __mul__


def as_interval(x):
    if isinstance(x, I):
        return x
    assert isinstance(x, int)
    return I(x * Q, x * Q)


# Machin's formula, alternating tails smaller than 10^-20.
def arctan_reciprocal(q):
    return sum(as_interval((-1)**j) / ((2*j+1)*q**(2*j+1))
               for j in range(16)) + I(-1, 1)


pi = 16 * arctan_reciprocal(5) - 4 * arctan_reciprocal(239)
alpha = as_interval(56) / 100
beta = as_interval(66) / 100


def trig(theta):
    # Apply the series at the midpoint to avoid interval overestimates.
    # The sine and cosine are 1-Lipschitz. The first omitted term
    # at an argument at most 1.6 has magnitude below 10^-18.
    a = (theta.lo + theta.hi) // 2
    assert 0 <= a <= Q * 8 // 5
    r = theta.hi - a + 1
    t = I(a, a)
    p = as_interval(1)
    c, s = I(-r, r), I(-r, r)
    for j in range(16):
        c += p / factorial(2*j)
        s += (p*t) / factorial(2*j+1)
        p = -p*t*t
    return c, s


def log_range(t):
    z = (t - 1) / (t + 1)
    assert max(z.hi, -z.lo) * 3 <= Q + 100
    v, p = I(-20, 20), 2*z
    for j in range(18):
        v += p / (2*j+1)
        p = p*z*z
    return v


def folded(t):
    # Reduce modulo pi, then take the absolute value.
    if t.lo > (pi / 2).hi:
        t -= pi
    if t.hi >= (pi / 2).lo:
        return None, 0
    if t.lo >= 0:
        return t, 1
    if t.hi <= 0:
        return -t, -1
    return None, 0


ca, sa = trig(alpha)
edge = alpha + pi / 4
ln2 = log_range(as_interval(2))


def F(t):
    x, _ = folded(t)
    if x is None:
        return ln2 / 2
    if x.hi <= alpha.lo:
        return log_range(trig(x)[0] / ca)
    if x.lo >= alpha.hi and x.hi < edge.lo:
        c, s = trig(x - alpha)
        return log_range(c+s)
    return ln2 / 2


def slope_and_curvature(t):
    x, sign = folded(t)
    if x is None:
        return None
    if x.hi < alpha.lo:
        c, s = trig(x)
        u = -s/c
        den = c.square() * (sa.square() - s.square())
        if den.lo <= 0:
            return None
        return sign*u, u.square() + ca.square()/den
    if x.lo > alpha.hi and x.hi < edge.lo:
        c, s = trig(x - alpha)
        u = (c-s)/(c+s)
        if u.lo <= 0 or s.lo <= 0:
            return None
        return sign*u, as_interval(1)/u + 2*c*c/(s*(c+s))
    if x.lo > edge.hi:
        return as_interval(0), as_interval(1)
    return None


def G(t):
    left = slope_and_curvature(t)
    right = slope_and_curvature(t-beta)
    if left is None or right is None:
        return I(0, 0)
    diff = left[0] - right[0]
    lower = max(0, diff.lo, -diff.hi)
    return I(lower, lower).square() / (left[1] + right[1])


M = 4096
mean_f = sum(F(pi*(2*i+1)/(2*M)) for i in range(M)) / M + pi / (2*M)
mean_g = sum(G(I((pi*i/M).lo, (pi*(i+1)/M).hi)) for i in range(M)) / M
assert mean_f.hi * 10000 < 2083 * Q
assert mean_g.lo * 1000 > 29 * Q
result = 2 * (mean_f - mean_g/pi.square()) / ln2
assert result.hi * 1000 < 593 * Q
print("Mean log cost upper bound", mean_f.hi/Q)
print("Mean gain numerator lower bound", mean_g.lo/Q)
print("Average log2 squared cost upper bound", result.hi/Q)
