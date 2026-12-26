"""Fit a room of 263 bots to everything the page published. python3 fit.py SEED SECONDS [more]"""

import sys, pickle, time
from sim import *


@njit(cache=True)
def refsim(K, ref, W, MX, rooms, seed, size):  # one ref bot plus size-1 random bots per room
    np.random.seed(seed)
    n = len(K)
    pay = np.zeros(n)
    pl = np.zeros(n)
    wn = np.zeros(101)
    won = 0
    rp = 0
    tp = 0.0
    np_ = 0
    pc = np.zeros(101)
    B = np.zeros((size, 4), np.int64)
    id_ = np.zeros(size, np.int64)
    pk = np.zeros(size, np.int64)
    for r in range(rooms):
        B[0] = ref
        id_[0] = -1
        for q in range(1, size):
            i = np.random.randint(n)
            B[q] = K[i]
            id_[q] = i
        h = np.zeros(101, np.int64)
        for rnd in range(1, 21):
            g = np.zeros(101, np.int64)
            for q in range(size):
                p = min(100, max(1, pick(B[q, 0], B[q, 1], B[q, 2], B[q, 3], h, rnd, np.random.random(), W, MX)))
                pk[q] = p
                g[p] += 1
                tp += p
                np_ += 1
                if q > 0:
                    pc[p] += 1
            for q in range(1, size):
                pl[id_[q]] += 1
            for v in range(1, 101):
                if g[v] == 1:
                    won += 1
                    wn[v] += 1
                    for q in range(size):
                        if pk[q] == v:
                            if q == 0:
                                rp += 1
                            else:
                                pay[id_[q]] += 1
                    break
            h = g
    return rp / (rooms * 20), pay, pl, wn / won, won / (rooms * 20), tp / np_, pc / pc.sum()


BAND = np.array(S["analysis"]["room"]["bands"])
REFS = np.array([[0, 3, 0, 0], [9, 0, 0, 0], [10, 0, 0, 0], [11, 0, 0, 0]] + [[0, k, 0, 0] for k in (2, 4, 5, 6, 7, 8)])
TR = np.array([0.0852, 0.0678, 0.0809, 0.0803])
WP = np.array(S["winningPicks"][1:], float)
WP /= WP.sum()
STY = np.array([0.0574, 0.0654, 0.0638, 0.0571, 0.0616])


def lib(rng):
    fixed = [(0, k, 0, 0) for k in (2, 4, 5, 6, 7, 8, 9, 10, 2, 4, 5)]
    rand = (
        [(1, 1, 3, 0)] * 4
        + [(1, 1, k, 0) for k in (4, 5, 5, 6, 7, 8, 10, 12)]
        + [(1, 2, 5, 0), (1, 2, 6, 0), (1, 3, 7, 0), (1, 4, 8, 0), (1, 3, 5, 0), (1, 2, 4, 0)]
        + [(2, i, 0, 0) for i in (0, 1, 1, 1, 2, 2, 3, 7, 9)]
    )
    rand += [(1, 1, 15, 0), (1, 1, 20, 0), (1, 1, 30, 0), (1, 1, 100, 0), (1, 3, 12, 0), (1, 5, 10, 0), (1, 1, 2, 0)]
    fixed += [(0, k, 0, 0) for k in (11, 13, 17, 42, 100)]
    rnd = [(8, a, b, 0) for a in (1, 2, 3) for b in (3, 4, 5, 6)]
    hist = []
    for c in (0, 1, 2, 3, 4, 5, 8, 7, 9):
        hist += (
            [(3, 1, b, c) for b in (4, 6, 8, 12)]
            + [(3, 2, 8, c), (3, 3, 9, c), (4, 1, 8, c), (4, 2, 8, c), (4, 1, 4, c)]
            + [(5, a, b, c) for a, b in ((1, 3), (1, 4), (1, 5), (1, 6), (1, 8), (2, 6), (3, 7))]
            + [(6, 1, b, c) for b in (3, 4, 5, 6, 8)]
            + [(7, a, 0, c) for a in (-1, 0, 1, 2)]
        )
        hist += (
            [(12, a, b, c) for a in (30, 50, 70) for b in (1, 2, 5, 6)]
            + [(14, k, 0, c) for k in (2, 3)]
            + [(13, a, b, c) for a in (3, 8, 15) for b in (5, 6, 8, 10)]
        )
        hist += (
            [(17, a, b, c) for a, b in ((1, 4), (1, 6), (1, 8), (2, 6), (3, 8), (1, 10))]
            + [(18, a, b, c) for a, b in ((1, 5), (1, 7), (1, 10), (2, 8), (3, 9))]
            + [(19, 1, 10, c), (19, 2, 10, c)]
            + [(20, a, b, c) for a, b in ((1, 3), (1, 5), (1, 6), (2, 5))]
            + [(21, a, 0, c) for a in (2, 3, 5)]
            + [(2, c, 0, 0)] * 3
        )
        hist += [(15, a, b, k) for a, b, k in ((1, 2, 99), (4, 1, 3), (5, 1, 3), (4, 2, 3), (6, 2, 4), (5, 3, 3))]
    return [np.array(q) for q in (fixed, rand, rnd, hist)]


def fit(seed, secs, start=None):
    rng = np.random.default_rng(seed)
    L = lib(rng)
    cnt = [11, 59, 4, 176]
    ST = np.r_[np.zeros(9, int), np.ones(12, int), np.full(59, 2), np.full(4, 3), np.full(179, 4)]

    def full(I):
        return np.vstack(
            [
                np.tile([0, 1, 0, 0], (9, 1)),
                [[0, 3, 0, 0]],
                L[0][I[0]],
                L[1][I[1]],
                L[2][I[2]],
                L[3][I[3]],
                [[9, 0, 0, 0], [10, 0, 0, 0], [11, 0, 0, 0]],
            ]
        )

    if start is None:
        conc = rng.uniform(0.15, 1.0)
        I = []
        for l, c in zip(L, cnt):
            w = rng.gamma(conc, 1, len(l)) + 1e-9
            I.append(rng.choice(len(l), c, p=w / w.sum()))
    else:
        I = start

    def en(I, rooms, sd, full_=False):
        K = full(I)
        r = [refsim(K, REFS[j], WF, MX, rooms, sd * 10 + j, 15) for j in range(len(REFS))]
        rp = np.array([x[0] for x in r])
        hi = rp[4:]
        rp = rp[:4]
        pc = np.mean([x[6] for x in r], 0)
        bd = np.r_[pc[1:6], pc[6:11].sum(), pc[11:].sum()]
        pay = sum(x[1] for x in r)
        pl = sum(x[2] for x in r)
        wn = sum(x[3] for x in r) / len(r)
        sty = np.array([pay[ST == k].sum() / pl[ST == k].sum() for k in range(5)])
        won = np.mean([x[4] for x in r])
        ap = np.mean([x[5] for x in r])
        e = (
            (((rp - TR) / 0.002) ** 2 * [1, 1, 1, 1]).sum()
            + (((wn[1:13] - WP[:12]) / 0.008) ** 2).sum()
            + (((sty - STY) / [0.003, 0.004, 0.0015, 0.006, 0.001]) ** 2).sum()
            + ((won - S["wonShare"]) / 0.01) ** 2
            + ((ap - S["avgPick"]) / 0.15) ** 2
            + ((np.maximum(0, hi - 0.080) / 0.0025) ** 2).sum()
            + (((bd - BAND) / 0.02) ** 2).sum()
        )
        return (e, np.r_[rp, hi], wn, sty, won, ap, K, ST) if full_ else e

    t0 = time.time()
    e = en(I, 500, seed)
    k = 0
    while time.time() - t0 < secs:
        f = (time.time() - t0) / secs
        T_ = (30 if start is None else 8) * (0.5 / 30) ** f
        k += 1
        J = [x.copy() for x in I]
        for _ in range(max(1, int(12 * (1 - f)))):
            g = rng.choice(4, p=[0.1, 0.25, 0.05, 0.6])
            old = rng.integers(len(L[g]))
            idx = rng.integers(cnt[g])
            # move a whole block sometimes: all copies of one template jump together
            z = rng.random()
            if z < 0.25:
                J[g][J[g] == J[g][idx]] = old
            elif z < 0.5:
                J[g][rng.integers(cnt[g], size=6)] = old
            else:
                J[g][idx] = old
        q = en(J, 500, seed)
        if q <= e or rng.random() < np.exp((e - q) / T_):
            e = q
            I = J
    return en(I, 3000, seed + 777, True) + (k, I)


if __name__ == "__main__":
    s = int(sys.argv[1])
    r = fit(s, float(sys.argv[2]), pickle.load(open(f"fit_{s}.pkl", "rb"))[-1] if len(sys.argv) > 3 else None)
    pickle.dump(r, open(f"fit_{s}.pkl", "wb"))
    print(
        s,
        "err %.0f" % r[0],
        "refs 3/NET/2nd/3rd",
        r[1].round(4),
        "styles",
        r[3].round(4),
        "won %.3f avg %.2f" % (r[4], r[5]),
        "win",
        (r[2][1:9] * 100).round(0),
        r[8],
        flush=True,
    )
