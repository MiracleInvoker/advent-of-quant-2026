"""Reindeer Fly-Off: exact scoring of plans (first, after low, after mid, after high) against a room."""

import json, numpy as np
from pathlib import Path

HERE = Path(__file__).resolve().parent

from numba import njit, prange

D = json.load(open(HERE.parent / "data.json"))
firsts = np.array(D["stats"]["custom"]["firsts"])


@njit(cache=True)
def alive_pts(h, a, b, c):  # expected points of height h vs a,b at fog c
    if h > c:
        return 0.0
    p = 2.0
    for o in (a, b):
        if o <= c:
            p -= 1.0 if o > h else 0.5 if o == h else 0.0
    # with three alive: rank 1->2, 2->1, 3->0 ; two alive ->2,1
    return p


@njit(cache=True)
def score(h, a, b):
    s = 0.0
    for c in range(1, 101):
        s += alive_pts(h, a, b, c)
    return s / 100


@njit(cache=True)
def exp_height(h, a, b):
    # closed form of score: (101-h)/100*2 - overlap penalties
    s = 2.0 * (101 - h)
    for o in (a, b):
        if o > h:
            s -= 101 - o
        elif o == h:
            s -= 0.5 * (101 - h)
    return s / 100


@njit(cache=True)
def play(p, q, r):  # expected first and second flight score of plan p vs q,r. ties in height ordered at random
    f = exp_height(p[0], q[0], r[0])
    H = (p[0], q[0], r[0])
    tot = 0.0
    w = 0.0
    # enumerate tie orders by perturbations
    for perm in ((0, 1, 2), (0, 2, 1), (1, 0, 2), (1, 2, 0), (2, 0, 1), (2, 1, 0)):  # rank bonus
        e0 = H[0] + perm[0] * 0.1
        e1 = H[1] + perm[1] * 0.1
        e2 = H[2] + perm[2] * 0.1
        a = (e0 > e1) + (e0 > e2)
        b = (e1 > e0) + (e1 > e2)
        c = (e2 > e0) + (e2 > e1)
        tot += exp_height(p[1 + a], q[1 + b], r[1 + c])
        w += 1
    return f, tot / w


@njit(parallel=True, cache=True)
def vs_room(P, R):  # each plan in P against all pairs in room R
    n = len(R)
    out = np.zeros((len(P), 2))
    for i in prange(len(P)):
        f = 0.0
        s = 0.0
        for a in range(n):
            for b in range(a + 1, n):
                x, y = play(P[i], R[a], R[b])
                f += x
                s += y
        k = n * (n - 1) / 2
        out[i, 0] = f / k
        out[i, 1] = s / k
    return out
