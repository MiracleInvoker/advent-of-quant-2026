"""Rebuild 346 plans that match the published first heights, medians, bands and scores. python3 fit.py SEED"""

import sys, pickle
from lib import *

C = D["stats"]["custom"]
n = 346
Fi = np.repeat(np.arange(1, 101), firsts)
iM = int(np.flatnonzero(Fi == 53)[0])
iW = int(np.flatnonzero(Fi == 56)[0])
CNT = np.r_[0, firsts].astype(float)


def weights():
    """W[p,o,a,b]: chance that p is at place a and o at place b (0 low..2 high) in a random trio with p and o"""
    W = np.zeros((101, 101, 3, 3))
    for hp in range(1, 101):
        for ho in range(1, 101):
            c = CNT.copy()
            c[hp] -= 1
            c[ho] -= 1
            if c.min() < 0:
                if hp == ho and CNT[hp] == 1:
                    continue
                c = np.maximum(c, 0)
            if CNT[hp] == 0 or CNT[ho] == 0:
                continue
            c = c / c.sum()
            Lp, Lo = c[:hp].sum(), c[:ho].sum()
            ep, eo = c[hp], c[ho]
            if hp == ho:
                lo, hi, eq = Lp, 1 - Lp - ep, ep
                for a, b in ((0, 1), (1, 0)):
                    W[hp, ho, a + 1, b + 1] += lo / 2
                    W[hp, ho, a, b] += hi / 2
                for a in range(3):
                    for b in range(3):
                        if a != b:
                            W[hp, ho, a, b] += eq / 6
            else:
                s = hp < ho
                l, h = min(hp, ho), max(hp, ho)
                cl, ch = c[l], c[h]
                below = c[:l].sum()
                mid = c[l + 1 : h].sum()
                above = c[h + 1 :].sum()
                pr = {(1, 2): below + cl / 2, (0, 2): mid + cl / 2 + ch / 2, (0, 1): above + ch / 2}  # (place of lower, place of higher)
                for (a, b), q in pr.items():
                    W[hp, ho, (a if s else b), (b if s else a)] += q
    return W


WW = weights()
G = np.zeros((101, 101))  # G[h,o] loss
for h in range(1, 101):
    for o in range(1, 101):
        G[h, o] = (101 - o) if o > h else (0.5 * (101 - h) if o == h else 0)
G /= 100
FF = vs_room(np.c_[np.arange(1, 101), np.ones((100, 3), int)], np.c_[Fi, Fi * 0 + 1, Fi * 0 + 1, Fi * 0 + 1])  # includes self in room; fixed below


def first_scores():
    out = np.zeros(n)
    cache = {}
    for i, h in enumerate(Fi):
        if h not in cache:
            R = np.delete(Fi, i)
            cache[h] = vs_room(np.array([[h, 1, 1, 1]]), np.c_[R, R * 0 + 1, R * 0 + 1, R * 0 + 1])[0, 0]
        out[i] = cache[h]
    return out


F1 = first_scores()


@njit(cache=True)
def pair(hp, ap, ho, ao, WW, G):
    s = 0.0
    for a in range(3):
        for b in range(3):
            w = WW[hp, ho, a, b]
            if w > 0:
                s += w * G[ap[a], ao[b]]
    return s


@njit(cache=True)
def second(h, ap, Fi, A, skip, WW, G):
    m = len(Fi)
    s = 0.0
    pl = np.zeros(3)
    k = 0
    for o in range(m):
        if o == skip:
            continue
        s += pair(h, ap, Fi[o], A[o], WW, G)
        k += 1
        for a in range(3):
            for b in range(3):
                pl[a] += WW[h, Fi[o], a, b]
    base = 0.0
    for a in range(3):
        base += pl[a] / k * 2 * (101 - ap[a]) / 100
    return base - 2 * s / k


@njit(cache=True)
def med(v):
    return np.median(v)


@njit(cache=True)
def energy(sc, F1, A, band, bt, avg2, m_t, iM, iW, tM, tW, meds):
    n = len(sc)
    e = abs(sc[iM] - tM) / 0.0004 + abs(sc[iW] - tW) / 0.0004 + abs(sc.mean() - avg2) / 0.0008
    tot = sc + F1
    for k in range(10):
        c = 0
        s = 0.0
        for i in range(n):
            if band[i] == k:
                c += 1
                s += tot[i]
        if c > 0:
            e += abs(s / c - bt[k]) / 0.006
    e += abs(np.median(tot) - m_t) / 0.004
    for k in range(3):
        e += abs(np.median(A[:, k].astype(np.float64)) - meds[k]) / 0.7
    t = tot[iM]
    r = 0
    ex = 0.0
    for i in range(n):
        if i != iM:
            if tot[i] > t:
                r += 1
            if i != iW:
                ex += max(0.0, tot[i] - tot[iW] + 0.002)
    return e + abs(r - 25) / 1.5 + ex / 0.01


@njit(cache=True)
def anneal(Fi, A, prop, F1, WW, G, band, bt, avg2, m_t, iM, iW, tM, tW, meds, steps, seed, t0, t1):
    np.random.seed(seed)
    n = len(Fi)
    sc = np.zeros(n)
    for i in range(n):
        sc[i] = second(Fi[i], A[i], Fi, A, i, WW, G)
    e = energy(sc, F1, A, band, bt, avg2, m_t, iM, iW, tM, tW, meds)
    old = np.zeros(3, np.int64)
    for s in range(steps):
        t = t0 * (t1 / t0) ** (s / steps)
        i = np.random.randint(n)
        if i == iM or i == iW:
            continue
        old[:] = A[i]
        new = old.copy()
        if np.random.random() < 0.5:
            new[:] = prop[np.random.randint(len(prop))]
        else:
            k = np.random.randint(3)
            new[k] = min(100, max(1, new[k] + np.random.randint(-6, 7)))
        ns = sc.copy()
        for o in range(n):
            if o != i:
                ns[o] += 2 / (n - 1) * (pair(Fi[o], A[o], Fi[i], old, WW, G) - pair(Fi[o], A[o], Fi[i], new, WW, G))
        A[i] = new
        ns[i] = second(Fi[i], new, Fi, A, i, WW, G)
        f = energy(ns, F1, A, band, bt, avg2, m_t, iM, iW, tM, tW, meds)
        if f <= e or np.random.random() < np.exp((e - f) / t):
            e = f
            sc = ns
        else:
            A[i] = old
    return A, sc, e


def fit(seed, steps=60000):
    rng = np.random.default_rng(seed)

    def draw(k):
        out = []
        for _ in range(k):
            u = rng.random()
            hi = lambda: int(np.clip(rng.normal(50, 8), 1, 100))
            lo = lambda: int(np.clip(rng.gamma(2, 5), 1, 100))
            an = lambda: int(rng.integers(1, 75))
            z = [lo, hi, an]
            p = rng.dirichlet([1, 1, 1])
            out.append([z[rng.choice(3, p=p)]() for _ in range(3)])
        return np.array(out)

    A = draw(n)
    prop = draw(4000)
    A[iM] = [6, 8, 51]
    A[iW] = [11, 12, 14]
    band = np.minimum(9, (Fi - 1) // 10)
    bt = np.array([b["total"] for b in C["bands"]])
    A, sc, e = anneal(
        Fi,
        A,
        prop,
        F1,
        WW,
        G,
        band,
        bt,
        C["avgSecond"],
        C["median"],
        iM,
        iW,
        D["mine"]["record"]["s"],
        C["winner"]["second"],
        np.array(C["medians"]["after"], float),
        steps,
        seed,
        6.0,
        0.05,
    )
    return A, sc, e


if __name__ == "__main__":
    s = int(sys.argv[1])
    A, sc, e = fit(s)
    pickle.dump((A, sc, e), open(f"fit_{s}.pkl", "wb"))
    tot = sc + F1
    print(
        s,
        "err",
        round(e, 2),
        "mine",
        sc[iM].round(4),
        "win",
        sc[iW].round(4),
        "avg",
        sc.mean().round(4),
        "med",
        np.median(A, 0),
        np.median(tot).round(4),
        "rank",
        (tot > tot[iM]).sum() + 1,
        "F1 avg",
        F1.mean().round(4),
        flush=True,
    )
