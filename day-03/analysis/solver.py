"""Day 3, Stocking Stakes. Exact payoffs, the closed-form solution and its best whole-card version.

python3 solver.py          closed form, best rounding, cluster margins (numpy)
python3 solver.py lp       also the exact linear program (scipy)
"""

import sys
import numpy as np

N = 101
c = np.arange(N)
S = np.sign(c[:, None] - c[None, :])  # opener card i vs responder j : +1 opener higher
CHK, B1, B4 = 0, 1, 2
F, C1, CA = 0, 1, 2


# U[a][r][i,j] opener net chips
def U(a, r):
    if a == CHK:
        return S * 1
    if a == B1:
        return np.ones((N, N), int) if r == F else S * 2
    return S * 5 if r == CA else np.ones((N, N), int)


T = np.array([[U(a, r) for r in range(3)] for a in range(3)])  # a,r,i,j
AM = {"k": CHK, "s": B1, "b": B4}
RM = {"f": F, "s": C1, "a": CA}


def parse(p):
    cu, oa, rc, ra = p.lower().split("/")

    def ex(cu, acts, M):
        cu = [int(x) for x in cu.split(",")]
        out = np.zeros(N, int)
        lo = 0
        for hi, a in zip(cu + [100], acts):
            out[lo : hi + 1] = M[a]
            lo = hi + 1
        return out

    return ex(cu, oa, AM), ex(rc, ra, RM)


def opener_chips(o, r):
    return int(T[o[:, None], r[None, :], c[:, None], c[None, :]].sum())


def match(p, q):
    return opener_chips(p[0], q[1]) - opener_chips(q[0], p[1])


# ---- closed form and best rounding near it
from fractions import Fraction as Fr
from itertools import product

e = Fr(13, 31)
a = (1 - e) / 9
b = 2 * a
c_ = (1 + e) / 2
d = (5 + e) / 6
g = (1 + e) / 2
print(
    "continuous cutoffs in 31sts",
    [str(x * 31) for x in (a, b, c_, d, e, g)],
    "cards",
    [round(float(x * 101), 2) for x in (a, b, c_, d, e, g)],
    "4/31=",
    4 / 31,
    "LP",
    1316 / 10201,
    "4/31*10201",
    4 / 31 * 10201,
)
Tj = T  # a,r,i,j
cs = np.concatenate([np.zeros((3, 3, 1, N), int), np.cumsum(T, axis=2)], 2)  # over opener cards


def og(a, b, c, d):  # guaranteed chips of opener with counts of cards
    blocks = [(2, 0, a), (1, a, b), (0, b, c), (1, c, d), (2, d, N)]
    return int(sum(cs[A, :, h] - cs[A, :, l] for A, l, h in blocks).min(0).sum())


cr = np.concatenate([np.zeros((3, 3, N, 1), int), np.cumsum(T, axis=3)], 3)


def rg(e, g):
    return int((cr[:, 0, :, e] + cr[:, 1, :, g] - cr[:, 1, :, e] + cr[:, 2, :, N] - cr[:, 2, :, g]).max(0).sum())


O = sorted(((og(a, b, c1, d1), a, b, c1, d1) for a, b, c1, d1 in product(range(3, 11), range(9, 18), range(67, 76), range(87, 96))), reverse=True)
R = sorted((rg(e, g), e, g) for e in range(36, 49) for g in range(66, 78))
print("best opener guarantees (chips; #cards below each cutoff)", O[:8])
print("mode opener 6,13,71,92:", og(6, 13, 71, 92), " mine 7,13,72,91:", og(7, 13, 72, 91))
print("best responder", R[:6], " 43/72", rg(43, 72), " 43/71", rg(43, 71))

# ---- my margin against every published cluster, in chips over 20,402 hands
P = {
    "mine": "6,12,71,90/BSKSB/42,70/FSA",
    "mode36": "5,12,70,91/bsksb/42,71/fsa",
    "c15": "6,12,71,90/bsksb/42,71/fsa",
    "c12": "20,40,60,80/bsksb/33,66/fsa",
    "c9a": "6,12,70,91/sbksb/42,71/fsa",
    "c9b": "20,40,60,80/kkksb/33,66/fsa",
}
Q = {k: parse(v) for k, v in P.items()}
print("%-8s" % "", *["%8s" % k for k in P])
for a in P:
    print("%-8s" % a, *["%8d" % match(Q[a], Q[b]) for b in P])

# ---- what each one-card change is worth
P = {
    "mode36": "5,12,70,91/bsksb/42,71/fsa",
    "c15": "6,12,71,90/bsksb/42,71/fsa",
    "c12": "20,40,60,80/bsksb/33,66/fsa",
    "c9a": "6,12,70,91/sbksb/42,71/fsa",
    "c9b": "20,40,60,80/kkksb/33,66/fsa",
}
Q = {k: parse(v) for k, v in P.items()}
base = parse(P["mode36"])
mods = {
    "bet 4 (not 1) with 6": (6, None),
    "check (not bet 1) 71": (71, None),
    "bet 4 (not 1) with 91": (91, None),
    "call any (not 1) with 71": (None, 71),
}
me = parse("6,12,71,90/bsksb/42,70/fsa")
print("%-26s" % "single change to mode36", *["%7s" % k for k in Q])
for k, (oi, ri) in mods.items():
    o, r = base[0].copy(), base[1].copy()
    if oi is not None:
        o[oi] = me[0][oi]
    if ri is not None:
        r[ri] = me[1][ri]
    print("%-26s" % k, *["%7d" % (match((o, r), Q[q]) - match(base, Q[q])) for q in Q])
print("%-26s" % "all four", *["%7d" % (match(me, Q[q]) - match(base, Q[q])) for q in Q])
print("opener part/responder part, me vs each")
for q in Q:
    print(q, opener_chips(me[0], Q[q][1]), -opener_chips(Q[q][0], me[1]))

# ---- linear program
if "lp" in sys.argv:
    # opener LP: max sum_{j} v_j s.t. v_j <= sum_i sum_a x[i,a] T[a,r,i,j]  for all r ; sum_a x[i,a]=1
    def solve_open():
        from scipy.optimize import linprog

        nx = N * 3
        nv = N
        # responder info set: (card j, facing bet1) , (card j facing bet4)? The reply rule in the contest: fold / call 1 / call any (one plan per card)
        A = np.zeros((N * 3, nx + nv))
        for j in range(N):
            for r in range(3):
                A[j * 3 + r, nx + j] = 1
                for a in range(3):
                    A[j * 3 + r, a * N : (a + 1) * N] = -T[a, r, :, j]
        Aeq = np.zeros((N, nx + nv))
        for i in range(N):
            Aeq[i, [i, N + i, 2 * N + i]] = 1
        res = linprog(
            np.r_[np.zeros(nx), -np.ones(nv)],
            A_ub=A,
            b_ub=np.zeros(N * 3),
            A_eq=Aeq,
            b_eq=np.ones(N),
            bounds=[(0, 1)] * nx + [(None, None)] * nv,
            method="highs",
        )
        return -res.fun, res.x[:nx].reshape(3, N)

    def solve_resp():
        from scipy.optimize import linprog

        nx = N * 3
        nv = N
        A = np.zeros((N * 3, nx + nv))
        for i in range(N):
            for a in range(3):
                A[i * 3 + a, nx + i] = -1
                for r in range(3):
                    A[i * 3 + a, r * N : (r + 1) * N] = T[a, r, i, :]
        Aeq = np.zeros((N, nx + nv))
        for j in range(N):
            Aeq[j, [j, N + j, 2 * N + j]] = 1
        res = linprog(
            np.r_[np.zeros(nx), np.ones(nv)],
            A_ub=A,
            b_ub=np.zeros(N * 3),
            A_eq=Aeq,
            b_eq=np.ones(N),
            bounds=[(0, 1)] * nx + [(None, None)] * nv,
            method="highs",
        )
        return res.fun, res.x[:nx].reshape(3, N)

    v, x = solve_open()
    w, y = solve_resp()
    print("value to opener chips per 10201 hands", v, w, "per hand", v / N / N)

    def show(x, names):
        lo = 0
        for i in range(1, N + 1):
            if i == N or not np.allclose(x[:, i], x[:, lo], atol=1e-6):
                print(f"{lo}-{i - 1}", {n: round(float(p), 3) for n, p in zip(names, x[:, lo]) if p > 1e-6})
                lo = i

    show(x, ["chk", "b1", "b4"])
    print()
    show(y, ["fold", "c1", "ca"])

    def br_vs_open(o):  # best responder total (min opener chips)
        return sum(min(T[o, r, c, j].sum() for r in range(3)) for j in range(N))

    def br_vs_resp(r):
        return sum(max(T[a, r, i, c].sum() for a in range(3)) for i in range(N))

    P = {
        "mine": "6,12,71,90/BSKSB/42,70/FSA",
        "mode36": "5,12,70,91/bsksb/42,71/fsa",
        "c15": "6,12,71,90/bsksb/42,71/fsa",
        "c12": "20,40,60,80/bsksb/33,66/fsa",
        "c9a": "6,12,70,91/sbksb/42,71/fsa",
        "c9b": "20,40,60,80/kkksb/33,66/fsa",
    }
    print("plan: opener guaranteed chips (v=%.2f), responder worst, max loss in a match (chips of 20402 hands)" % v)
    for k, p in P.items():
        o, r = parse(p)
        a, b = br_vs_open(o), br_vs_resp(r)
        print("%-8s %8d %8d  exploit %d" % (k, a, b, b - a))
