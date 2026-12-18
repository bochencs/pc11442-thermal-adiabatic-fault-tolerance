#!/usr/bin/env python3
"""Exact finite checks of gate, clock, and Gibbs identities.

Usage: python3 -I -B verify_pc11442.py
This checks algebra and finite examples. It cannot establish an asymptotic
fault-tolerance theorem or certify a physical bath.
"""
from dataclasses import dataclass
from fractions import Fraction as Q
from math import lcm
from random import Random


def check(ok, what):
    if not ok:
        raise AssertionError(what)


@dataclass(frozen=True)
class Scalar:
    """a + b sqrt(2) + i (c + d sqrt(2)), with rational coordinates."""
    a: Q = 0
    b: Q = 0
    c: Q = 0
    d: Q = 0

    def __add__(self, x):
        return Scalar(self.a+x.a, self.b+x.b, self.c+x.c, self.d+x.d)

    def __neg__(self):
        return Scalar(-self.a, -self.b, -self.c, -self.d)

    def conj(self):
        return Scalar(self.a, self.b, -self.c, -self.d)

    def __mul__(self, x):
        a, b, c, d = self.a, self.b, self.c, self.d
        e, f, g, h = x.a, x.b, x.c, x.d
        return Scalar(a*e + 2*b*f - c*g - 2*d*h,
                      a*f + b*e - c*h - d*g,
                      a*g + 2*b*h + c*e + 2*d*f,
                      a*h + b*g + c*f + d*e)


ZERO, ONE, I = Scalar(), Scalar(1), Scalar(c=1)
ROOT_HALF = Scalar(b=Q(1, 2))
PHASE = ROOT_HALF * (ONE + I)


def matrix(n, entry):
    return [[entry(j, k) for k in range(n)] for j in range(n)]


def diagonal(items):
    return matrix(len(items), lambda j, k: items[j] if j == k else ZERO)


def identity(n):
    return diagonal([ONE]*n)


def adj(a):
    return [[z.conj() for z in row] for row in zip(*a)]


def mul(a, b):
    check(len(a[0]) == len(b), "dimensions")
    cols = list(zip(*b))
    return [[sum((x*y for x, y in zip(row, col) if x != ZERO and y != ZERO), ZERO)
             for col in cols] for row in a]


def add(a, b):
    return [[x+y for x, y in zip(u, v)] for u, v in zip(a, b)]


def scale(z, a):
    if not isinstance(z, Scalar):
        z = Scalar(z)
    return [[z*x for x in row] for row in a]


def tensor(a, b):
    return [[x*y for x in u for y in v] for u in a for v in b]


def blocks(a, b, c, d):
    return [x+y for x, y in zip(a, b)] + [x+y for x, y in zip(c, d)]


def unitary(u):
    return mul(adj(u), u) == identity(len(u))


H = scale(ROOT_HALF, [[ONE, ONE], [ONE, -ONE]])
T = diagonal([ONE, PHASE])
CZ = diagonal([ONE, ONE, ONE, -ONE])
CX = matrix(4, lambda j, k: ONE if j == (0, 1, 3, 2)[k] else ZERO)
E = identity(2)
H0, H1 = tensor(H, E), tensor(E, H)
T0, T1 = tensor(T, E), tensor(E, T)
GATES = [H0, H1, T0, T1, CZ, CX]


def gate_paths():
    # On each arc W = cos(theta) A + sin(theta) B. Comparing
    # coefficients proves the identities for all angles on that arc.
    check(PHASE*PHASE == I and I*I == -ONE, "eighth root")
    check(mul(H1, mul(CZ, H1)) == CX, "CNOT conversion")
    for u in [H, T] + GATES + [mul(CX, mul(T0, H0))]:
        n = len(u)
        e, z = identity(n), diagonal([ZERO]*n)
        mid = blocks(z, scale(-1, adj(u)), u, z)
        end = blocks(u, z, z, adj(u))
        check(unitary(u), "gate unitarity")
        for a, b in [(identity(2*n), mid), (mid, end)]:
            cross = mul(adj(a), b)
            check(unitary(a) and unitary(b), "endpoint unitarity")
            check(add(cross, adj(cross)) == diagonal([ZERO]*(2*n)),
                  "mixed coefficient of unitarity")
            check([r[:n] for r in cross[:n]] == z,
                  "parallel transport on initial flag-zero subspace")
            for t in (Q(0), Q(1, 19), Q(1, 2), Q(1)):
                c, s = (1-t*t)/(1+t*t), 2*t/(1+t*t)
                w = add(scale(c, a), scale(s, b))
                dw = add(scale(-s, a), scale(c, b))
                check(unitary(w) and mul(adj(w), dw) == cross, "angular generator")
        check([r[:n] for r in end] == u + z, "flag returns with intended gate")
        # Third leg diag(U, X) with X going from U* through I to U.
        # Any derivative in the second block annihilates the first.
        for x in (adj(u), e, u):
            w = blocks(u, z, z, x)
            arbitrary = blocks(z, z, z, add(u, e))
            check(unitary(w) and [r[:n] for r in w] == u+z, "third leg")
            check([r[:n] for r in mul(adj(w), arbitrary)] == z+z,
                  "third leg has zero connection on flag zero")
        check(w == tensor(E, u), "no residual flag dependence")
    bad = blocks(diagonal([ZERO]*2), scale(-1, T), T, diagonal([ZERO]*2))
    check(add(bad, adj(bad)) != diagonal([ZERO]*4), "missing adjoint control")
    bad = scale(I, identity(4))
    check(unitary(bad) and [r[:2] for r in bad[:2]] != diagonal([ZERO]*2),
          "phase rotation has nonzero connection")


def clock_conjugation(rng):
    # A block diagonal unitary with blocks V_j sends every legal edge
    # G_j to V_j G_j V_{j-1}^*. At the end of the flag loop the active
    # block is U. On earlier histories it is subsequently undone.
    e = identity(4)
    for m in range(1, 13):
        gates = [rng.choice(GATES) for _ in range(m)]
        gates[0] = T0
        edges = [e]*m
        histories = [e]*(m+1)
        for p, u in enumerate(gates, start=1):
            # Legal clock j is 1^j 0^(m-j), bits numbered from 1.
            bit = [(1 << j)-1 for j in range(m+1)]
            v = [u if word & (1 << (p-1)) else mul(adj(u), u) for word in bit]
            edges = [mul(v[j], mul(g, adj(v[j-1])))
                     for j, g in enumerate(edges, start=1)]
            histories = [mul(a, b) for a, b in zip(v, histories)]
            check(edges == gates[:p] + [e]*(m-p), "layer unwinding")
            check(histories[0] == e, "input preserved after unwinding")
            for j, g in enumerate(edges, start=1):
                check(mul(g, histories[j-1]) == histories[j], "history relation")
        check(mul(T0, mul(e, adj(T0))) != gates[0], "omitted unwinding control")
    for m in range(1, 13):
        for word in range(1 << m):
            # The next bit being 1 after a 0 incurs a unary penalty.
            violations = (word >> 1) & ~word
            check((violations == 0) == ((word & (word+1)) == 0),
                  "legal clock iff unary penalty vanishes")


def positive_above(diag, subdiag, bound, *, allow_equality=False):
    """Require strictly positive pivots up to the final scalar Schur complement."""
    check(len(diag) == len(subdiag)+1, "tridiagonal dimensions")
    d = lcm(bound.denominator, *(x.denominator for x in diag + subdiag))
    prev, curr = 1, int(d*(diag[0]-bound))
    for a, c in zip(diag[1:], subdiag):
        if curr <= 0:
            return False
        prev, curr = curr, int(d*(a-bound))*curr - int(d*c)**2*prev
    return curr >= 0 if allow_equality else curr > 0


def clock_gap(rng):
    count = 0
    for m in [1, 2, 3, 5, 9, 17, 38, 99, 256]:
        for delta in [Q(1), Q(3, 7), Q(1, 1 << 128),
                      Q(rng.randrange(1, 101), 101)]:
            b = delta / m
            beta = b*b
            # D x = (x_0 - x_1, ..., x_{m-1} - b x_m).
            v = [b]*m + [Q(1)]
            residual = [v[k] - v[k+1] for k in range(m-1)] + [v[m-1]-b*v[m]]
            check(not any(residual), "weighted null vector")
            norm2 = sum(y*y for y in v)
            check((norm2-1)/norm2 <= delta**2/m, "nonterminal probability")
            # Nonzero eigenvalues of D* D are the eigenvalues of D D*.
            free = [2]*(m-1) + [1+beta]
            forced = [2]*m + [beta]  # D* D plus input projector
            off = [-1]*(m-1) + [-b]
            lower = 1 / (m*m + (m+1)/beta)
            conservative = 1 / ((m + 1/beta)*(1+m)**2)
            check(0 < conservative <= lower <= Q(1, m*m), "gap comparison")
            # In the pinned data stage b may start at zero. The reduced
            # matrix D D* differs only by the final diagonal b^2 term.
            for x in (0, beta/4, beta):
                check(positive_above([2]*(m-1)+[1+x], [-1]*(m-1), Q(1, m*m),
                                     allow_equality=True), "pinned stage gap")
            check(positive_above(free, [-1]*(m-1), lower), "free sector gap")
            check(positive_above(forced, off, lower), "input sector gap")
            check(not positive_above([1]+forced[1:], off, lower),
                  "missing input penalty control")
            check(not positive_above(forced, off, 2*beta/norm2),
                  "overestimate above trial Rayleigh quotient")
            count += 1
    return count


def gibbs_check(weights, a, all_units=False):
    """Use positive rational s_j = exp(-beta E_j / 2)."""
    n = len(weights)
    s = diagonal([Scalar(x) for x in weights])
    zero = diagonal([ZERO]*n)
    check(adj(a) == a and min(weights) > 0, "thermal test data")
    # exp(beta(E_j-E_k)/2) = s_k / s_j. Thus the two filter
    # functions at these frequencies need no numerical exponentials.
    def tau(j, k):
        return (weights[k]-weights[j]) / (weights[k]+weights[j])

    jump = matrix(n, lambda j, k: Scalar(1-tau(j, k))*a[j][k])
    h = mul(adj(jump), jump)
    correction = matrix(n, lambda j, k: Scalar(c=tau(j, k)/2)*h[j][k])
    drift = add(scale(-I, correction), scale(Q(-1, 2), h))
    check(adj(correction) == correction, "Hermitian Hamiltonian correction")
    check(add(add(drift, adj(drift)), h) == zero, "trace preservation")
    check(mul(jump, s) == mul(s, adj(jump)), "jump balance")
    check(mul(drift, s) == mul(s, adj(drift)), "drift balance")

    def forward(rho):
        return add(mul(jump, mul(rho, adj(jump))),
                   add(mul(drift, rho), mul(rho, adj(drift))))

    def dual(x):
        return add(mul(adj(jump), mul(x, jump)), add(mul(adj(drift), x), mul(x, drift)))

    def sandwich(x):
        return mul(s, mul(x, s))

    check(forward(mul(s, s)) == zero, "stationary Gibbs state")
    if all_units:
        for j in range(n):
            for k in range(n):
                x = matrix(n, lambda r, c: ONE if (r, c) == (j, k) else ZERO)
                check(forward(sandwich(x)) == sandwich(dual(x)), "KMS intertwining")
    return h, s, correction


def thermal(rng):
    # A single transition with diagonal part makes the correction visible.
    h, s, correction = gibbs_check([Q(1), Q(1, 2)], H, True)
    check(mul(h, s) != mul(s, h), "omitting correction must fail")
    wrong = add(scale(I, correction), scale(Q(-1, 2), h))
    check(mul(wrong, s) != mul(s, adj(wrong)), "correction sign control")
    count = 1
    for n in [2, 3, 4, 5]:
        for k in range(10):
            weights = [Q(rng.randrange(1, 12), rng.randrange(1, 13)) for _ in range(n)]
            if k == 0:
                weights[0] = Q(1, 1 << 100)
            if k == 1:
                weights = [Q(1)]*n
            if k == 2:
                weights[-1] = weights[0]
            r = matrix(n, lambda j, l: Scalar(rng.randrange(-7, 8), c=rng.randrange(-4, 5)))
            gibbs_check(weights, add(r, adj(r)), k == 0)
            count += 1
    return count


def cat_majority():
    """Classical checks of the reversible ordered-pair parity logic."""
    ideal = faulty = 0
    for n in [5, 7, 9]:
        full = (1 << n)-1
        mask = [full ^ (1 << j) for j in range(n)]

        def records(x):
            return [((x ^ (full if (x >> j) & 1 else 0)) & mask[j])
                    for j in range(n)]

        def corrections(votes):
            return sum((1 << j) for j, r in enumerate(votes)
                       if 2*r.bit_count() > n)

        for x in range(1 << n):
            rec = records(x)
            check(rec == records(full ^ x), "complementary words have identical records")
            target = full if 2*x.bit_count() > n else 0
            check((x ^ corrections(rec)) == target, "perfect majority")
            ideal += 1
        # One arbitrary position may pollute all records involving it,
        # and a further single record may flip. For each unaffected voter
        # enumerate both values of the corrupted neighbor's vote and all
        # possibilities for the additional flipped record.
        for broken in range(n):
            for voter in range(n):
                if voter == broken:
                    continue
                for neighbor_vote in (0, 1):
                    for extra in range(n):
                        bad = (neighbor_vote << broken) ^ ((1 << extra) & mask[voter])
                        check(2*bad.bit_count() <= n, "spurious majority")
                        faulty += 1
    check(2*(0b110).bit_count() > 3, "length three failure control")
    return ideal, faulty


def code_checks():
    """Enumerate binary words on the 15 nonzero points and CSS syndromes."""
    full = (1 << 15) - 1
    linear = {sum((((i & a).bit_count() & 1) << (i-1)) for i in range(1, 16))
              for a in range(16)}
    shifted = {full ^ w for w in linear}
    affine = linear | shifted
    check(len(linear) == 16 and len(affine) == 32, "class sizes")
    check({w.bit_count() % 8 for w in linear} == {0}, "linear phase")
    check({w.bit_count() % 8 for w in shifted} == {7}, "shifted phase")
    for x in affine:
        for y in affine:
            a, b = int(x in shifted), int(y in shifted)
            check(((x ^ y) in shifted) == (a ^ b), "controlled addition")
            check((x & y).bit_count() % 2 == a*b, "controlled sign")
    orthogonal = {x for x in range(full+1)
                  if all((x & a).bit_count() % 2 == 0 for a in linear)}
    signs = {x for x in orthogonal if x.bit_count() % 2 == 0}
    check(len(signs) == 1024 and len(orthogonal) == 2048, "dual dimensions")
    check(min(w.bit_count() for w in signs if w) == 4, "sign stabilizer weight")
    check(min(w.bit_count() for w in orthogonal - signs) == 3, "logical sign")
    check(min(w.bit_count() for w in shifted) == 7, "logical shift")
    def syndrome(x, z):
        return (sum((((x & a).bit_count() & 1) << i) for i, a in enumerate(sorted(signs))),
                sum((((z & a).bit_count() & 1) << i) for i, a in enumerate(sorted(linear))))
    cases = [(0, 0)] + [(x << j, z << j) for j in range(15)
                        for x, z in [(1, 0), (0, 1), (1, 1)]]
    check(len({syndrome(*p) for p in cases}) == len(cases), "single-site recovery")
    check(syndrome(0, 1) == syndrome(0, 2 | 4), "two-site confusion control")
    check(any(w.bit_count() % 8 != 1 for w in shifted), "phase direction control")
    return len(cases)


def threshold_checks():
    from math import comb
    cases = 0
    for m in (2, 3, 4, 6, 10, 17, 36, 73):
        c = 4**m
        for p in (Q(0), Q(1), Q(1, 2*c), Q(2, 17), Q(1, 2**96)):
            total = sum(comb(m, j)*p**j*(1+p)**(m-j) for j in range(2, m+1))
            check(total <= c*p*p, "bad mass")
            cases += 1
        p = Q(1, 2*c)
        check(m*p*(1+p)**(m-1) > c*p*p, "uncorrected single-fault control")
        for k in range(8):
            check(c*p == Q(1, 2**(2**k)), "quadratic recursion")
            p = c*p*p
    return cases


def main():
    rng = Random(11442)
    gate_paths()
    print("PASS flag unitarity, parallel transport and return over Q(sqrt(2), i)")
    clock_conjugation(rng)
    print("PASS clock conjugation, 78 layer updates and 8190 clock words")
    print("PASS weighted history and exact gap lower bounds,", clock_gap(rng), "cases")
    print("PASS KMS and stationarity,", thermal(rng), "cases")
    print("PASS cat words and single-voter fault cases,", cat_majority())
    print("PASS CSS single-site syndromes,", code_checks(), "and fault counts,", threshold_checks())
    print("PASS negative controls")


if __name__ == "__main__":
    main()
