"""Maximum game: exact payoffs against a mean-field room. Signals 1..100, nine opponents drawn from the room."""

import json, numpy as np
from pathlib import Path

HERE = Path(__file__).resolve().parent

D = json.load(open(HERE.parent / "data.json"))


def tab(steps):  # [(x<=, bid)...]
    b = np.zeros(101, int)
    lo = 1
    for hi, v in steps:
        b[lo : hi + 1] = v
        lo = hi + 1
    return b[1:]


FIRST = tab([(62, 68), (71, 69), (74, 73), (76, 74), (78, 82), (82, 83), (83, 86), (86, 87), (89, 88), (90, 90), (97, 91), (100, 92)])
MINE = tab([(62, 73), (67, 74), (71, 76), (74, 78), (75, 80), (76, 82), (80, 83), (83, 86), (84, 87), (86, 88), (88, 89), (92, 90), (100, 91)])
x = np.arange(1, 101)
THIRD = np.where(x < 86, np.maximum(76, x + 1), np.where(x < 91, 90, 91)).astype(int)


def ev(P, n=9):
    """P[x,b]: probability an opponent has signal x+1 and bids b. Returns EV[x,b], my expected profit per auction."""
    # F(b,v)=P(bid<b,sig<=v), E(b,v)=P(bid<=b,sig<=v). win prob with ties: sum over k tied /(k+1) = [E^(n+1)-F^(n+1)]/((n+1)(E-F))
    cs = np.cumsum(P, 0)  # v
    E = np.cumsum(cs, 1)
    F = E - cs
    d = E - F
    with np.errstate(all="ignore"):
        H = np.where(d > 1e-12, (E ** (n + 1) - F ** (n + 1)) / ((n + 1) * d), F**n)  # P(all sig<=v and I win)
    H = np.vstack([np.zeros(H.shape[1]), H])  # v=0..100
    # E[max(x,V)1win] = x*H(x) + sum_{v>x} v*(H(v)-H(v-1))
    v = np.arange(101)[:, None]
    inc = v[1:] * np.diff(H, axis=0)
    tail = np.vstack([np.cumsum(inc[::-1], 0)[::-1], np.zeros(H.shape[1])])
    X = np.arange(1, 101)
    val = X[:, None] * H[1:] + tail[1:]
    b = np.arange(H.shape[1])
    return val - b * H[-1], H[-1]


def mix(bots, w):  # bots (k,100) ints
    P = np.zeros((100, 101))
    for b, q in zip(bots, w):
        P[np.arange(100), b] += q / 100
    return P / P.sum()
