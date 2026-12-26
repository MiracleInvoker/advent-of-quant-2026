"""Rebuild a room of 397 bidders that matches the published bids, style averages and top payoffs. python3 fit.py SEED (about a minute)"""

import sys, pickle
from lib import *

S = D["stats"]
TA = np.array([S["avgBid"][k] for k in ("x1", "x25", "x50", "x75", "x90", "x100")])
TM = S["analysis"]["room"]["bids"][0]
keys = ["over", "at", "s95", "s90", "s80", "s60", "low"]
bk = {b["key"]: b for b in S["analysis"]["shading"]}


def shade(b):
    return (b[49:] / x[49:]).mean()


if __name__ == "__main__" and len(sys.argv) < 2:
    print([(round(shade(b), 4), round(b[49:].sum() / x[49:].sum(), 4)) for b in (FIRST, MINE, THIRD)])
    sys.exit()


def bucket(s):
    return 0 if s > 1.0005 else 1 if s >= 0.9995 else 2 if s >= 0.95 else 3 if s >= 0.9 else 4 if s >= 0.8 else 5 if s >= 0.6 else 6


EM = np.array([np.mean(np.maximum(xx, 0)) for xx in x])


def emax(k):  # E[max(x, best of k)]
    c = (x / 100.0) ** k
    p = np.diff(np.r_[0, c])
    return np.array([(p * np.maximum(x, q)).sum() for q in x])


def library(rng, n):
    L = []
    for _ in range(n):
        u = rng.random()
        if u < 0.14:
            b = x * rng.choice([0.5, 0.6, 0.7, 0.75, 0.8, 0.85, 0.9, 0.9, 0.95, 0.97, 1.0]) + 0.0
        elif u < 0.30:
            a = rng.uniform(0, 90)
            b = a + (rng.uniform(max(a, 75), 97) - a) * x / 100
        elif u < 0.52:
            b = np.maximum(rng.integers(20, 92), x * rng.uniform(0.8, 1.02) + rng.integers(-3, 3))
        elif u < 0.66:
            b = emax(rng.choice([1, 2, 3, 5, 9, 9, 9])) - rng.integers(0, 14)
        elif u < 0.72:
            b = np.full(100, rng.integers(0, 95)) * 1.0
        elif u < 0.82:
            b = emax(9) * rng.uniform(0.6, 1.0)
        elif u < 0.90:
            b = np.maximum(rng.integers(55, 88), np.minimum(x + rng.integers(-2, 6), rng.integers(86, 94)))
        else:
            b = np.where(x < rng.integers(30, 95), rng.integers(0, 70), x * rng.uniform(0.85, 1.0))
        if rng.random() < 0.35:
            b = np.minimum(b, rng.integers(84, 96))
        L.append(np.clip(b, 0, 100).astype(int))
    return np.unique(np.array(L), axis=0)


def fit(seed, steps=75000):
    rng = np.random.default_rng(seed)
    L = library(rng, 2500)
    nb = np.array([bucket(shade(b)) for b in L])
    cnt = np.array([bk[k]["count"] for k in keys])
    cnt = cnt - np.array([3, 0, 0, 0, 0, 0, 0])
    I = []
    for k in range(7):
        I += list(rng.choice(np.flatnonzero(nb == k), cnt[k]))
    I = np.array(I)
    B0 = np.vstack([FIRST, MINE, THIRD])
    n = 394
    tgt = np.array([0.504821, 0.502845, 0.5001])
    avgp = np.array([bk[k]["avgPayoff"] for k in keys])
    bst = np.array([bk[k]["bestPayoff"] for k in keys])
    AR = np.arange(100)
    pos = [0, 24, 49, 74, 89, 99]
    P = np.zeros((100, 101))
    for b in list(L[I]) + list(B0):
        P[AR, b] += 1

    def energy(I, P, full=False):
        E, _ = ev(P / P.sum())
        t = E[AR, B0].mean(1)
        pl = E[AR, L[I]].mean(1)
        bb = nb[I]
        a = (L[I][:, pos].sum(0) + B0[:, pos].sum(0)) / 397
        av = np.array([(pl[bb == k].sum() + (t.sum() if k == 0 else 0)) / (cnt[k] + (3 if k == 0 else 0)) for k in range(7)])
        bs = np.array([pl[bb == k].max() for k in range(1, 7)])
        med = np.median(np.r_[pl, t])
        e = (
            (np.abs((t - tgt) / 0.0006)).sum()
            + (np.abs(a - TA) / 0.4).sum()
            + (np.abs(av - avgp) / 0.012).sum()
            + (np.abs(bs - bst[1:]) / 0.03).sum()
            + abs(med - S["medianPayoff"]) / 0.01
            + np.maximum(0, pl - 0.5000).sum() / 0.004
            + (np.abs((t[0] - t[1]) - 0.00198) / 0.0006)
        )
        return (e, t, a, av, bs, med, E, pl) if full else e

    e = energy(I, P)
    for s in range(steps):
        T_ = 3 * (0.05 / 3) ** (s / steps)
        k = rng.integers(n)
        c = np.flatnonzero(nb == nb[I[k]])
        j = c[rng.integers(len(c))]
        o = I[k]
        P[AR, L[o]] -= 1
        P[AR, L[j]] += 1
        I[k] = j
        f = energy(I, P)
        if f <= e or rng.random() < np.exp((e - f) / T_):
            e = f
        else:
            P[AR, L[o]] += 1
            P[AR, L[j]] -= 1
            I[k] = o
    r = energy(I, P, True)
    return seed, r[0], r[1:6], L[I], P / P.sum()


if __name__ == "__main__":
    r = fit(int(sys.argv[1]))
    pickle.dump(r, open(f"fit_{r[0]}.pkl", "wb"))
    print(r[0], round(r[1], 2), np.round(r[2][0], 4), "med", round(r[2][4], 4), flush=True)
