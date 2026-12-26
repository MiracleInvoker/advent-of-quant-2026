"""Rebuild 582 Blotto splits matching the published tower histograms, averages, common answers and the scores of four reference splits."""

import sys, re, pickle, numpy as np
from pathlib import Path

HERE = Path(__file__).resolve().parent

from numba import njit

V = np.array([1, 2, 3, 5, 8, 13, 21])
t = open(HERE.parent / "README.md").read()
rows = re.findall(r"^\| (0|\d+–\d+) +\|(.*)\|$", t, re.M)
H = np.array([[int(re.match(r"\s*(\d+)", c).group(1)) for c in r[1].split("|")] for r in rows])
assert H.shape == (21, 7) and (H.sum(0) == 582).all()
AVG = np.array([2.79, 2.45, 3.82, 8.71, 18.62, 19.21, 44.4])
bin_ = np.r_[0, (np.arange(1, 101) - 1) // 5 + 1]
FIX = [
    (8, [0, 0, 0, 0, 0, 0, 100]),
    (8, [0, 0, 0, 1, 31, 1, 67]),
    (4, [0, 0, 0, 0, 26, 0, 74]),
    (4, [6, 8, 10, 13, 16, 21, 26]),
    (3, [1, 2, 3, 10, 16, 26, 42]),
    (1, [6, 6, 11, 1, 1, 2, 73]),
    (1, [5, 0, 0, 20, 1, 1, 73]),
]
REF = np.array([[6, 6, 11, 1, 1, 2, 73], [5, 0, 0, 18, 2, 2, 73], [5, 0, 0, 20, 1, 1, 73], [7, 1, 1, 17, 34, 36, 4]])
TG = np.array([455 + 3.5, 470 + 6.5, 473.5, 453.5])  # points; draws count half


@njit(cache=True)
def pt(a, b):
    s = 0
    for k in range(7):
        s += (1, 2, 3, 5, 8, 13, 21)[k] * ((a[k] > b[k]) * 1 - (a[k] < b[k]) * 1)
    return 1.0 if s > 0 else 0.5 if s == 0 else 0.0


@njit(cache=True)
def anneal(X, nf, H, AVG, REF, TG, bin_, steps, seed, t0, t1):
    np.random.seed(seed)
    n = len(X)
    h = np.zeros((21, 7))
    av = np.zeros(7)
    sc = np.zeros(4)
    for x in X:
        for k in range(7):
            h[bin_[x[k]], k] += 1
            av[k] += x[k]
        for r in range(4):
            sc[r] += pt(REF[r], x)
    A = AVG * 582

    def en(h, av, sc):
        return np.abs(h - H).sum() + np.abs(av - A).sum() / 25 + np.abs(sc - TG).sum() * 1.0

    e = en(h, av, sc)
    y = np.zeros(7, np.int64)
    for s in range(steps):
        t = t0 * (t1 / t0) ** (s / steps)
        i = np.random.randint(nf, n)
        x = X[i]
        y[:] = x
        a = np.random.randint(7)
        b = np.random.randint(7)
        if a == b or x[a] == 0:
            continue
        if np.random.random() < 0.15:
            y[a], y[b] = x[b], x[a]
        else:
            d = min(x[a], np.random.randint(1, 16) if np.random.random() < 0.6 else x[a])
            y[a] -= d
            y[b] += d
        for k in (a, b):
            h[bin_[x[k]], k] -= 1
            h[bin_[y[k]], k] += 1
            av[k] += y[k] - x[k]
        ns = sc.copy()
        for r in range(4):
            ns[r] += pt(REF[r], y) - pt(REF[r], x)
        f = en(h, av, ns)
        if f <= e or np.random.random() < np.exp((e - f) / t):
            e = f
            sc = ns
            X[i] = y
        else:
            for k in (a, b):
                h[bin_[x[k]], k] += 1
                h[bin_[y[k]], k] -= 1
                av[k] -= y[k] - x[k]
    return X, e, sc


@njit(cache=True)
def val(p, X):
    s = 0.0
    for x in X:
        s += pt(p, x)
    return s


def go(seed):
    rng = np.random.default_rng(seed)
    P = []
    for k, p in FIX:
        P += [p] * k
    nf = len(P)
    while len(P) < 582:
        w = V ** rng.uniform(0.3, 2.2) * rng.gamma(rng.uniform(0.4, 3), 1, 7) * (rng.random(7) > rng.uniform(0, 0.35))
        if w.sum() == 0:
            continue
        z = np.floor(w / w.sum() * 100).astype(int)
        z[z.argmax()] += 100 - z.sum()
        P.append(z)
    X = np.array(P).astype(np.int64)
    X, e, sc = anneal(X, nf, H.astype(float), AVG, REF, TG, bin_, 2_500_000, seed, 4.0, 0.1)
    return X, e, sc


if __name__ == "__main__":
    s = int(sys.argv[1])
    X, e, sc = go(s)
    pickle.dump((X, e, sc), open(f"fit_{s}.pkl", "wb"))
    print(s, round(e, 1), sc, flush=True)
