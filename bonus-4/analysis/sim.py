"""LUPI rooms: 263 bots, rooms of about 15, 20 rounds, many shuffles. Bot kinds are small integers with parameters."""

import json, sys, numpy as np
from pathlib import Path

HERE = Path(__file__).resolve().parent

from numba import njit, prange
from net import W

D = json.load(open(HERE.parent / "data.json"))
S = D["stats"]
WF = W.astype(np.float64)


# kinds: 0 const a | 1 uniform a..b | 2 mix table row a | 3 lowest gap in a..b else c | 4 lowest count<=1 | 5 least crowded of a..b, lowest tie | 6 least crowded, highest tie | 7 last winner + a | 8 table by round | 9 NET | 10 second place bot | 11 third place bot | 12 gap w.p. a/100 else mix row b | 13 softmin over counts | 14 kth gap | 15 crowded(1)->a else b | 16 const with round-1
@njit(cache=True)
def net(h, rnd, u, W):
    if rnd == 1:
        st = (0.14, 0.29, 0.35, 0.47, 0.56, 0.68, 0.89)
        for i in range(7):
            if u < st[i]:
                return i + 1
        return 8
    n = h[1:].sum() - 15
    wide = h[12:].sum()
    v = W[64] + n * W[65] + wide * W[66]
    gap = 0
    win = 0
    for i in range(8):
        c = h[i + 1]
        v = v + W[6 * i + min(max(c, 0), 5)]
        if c == 0 and gap == 0:
            gap = 1
            v = v + W[48 + i]
        if c == 1 and win == 0:
            win = 1
            v = v + W[56 + i]
    best = 0
    bs = -1e18
    for i in range(8):
        s = W[75, i]
        for j in range(16):
            s += np.tanh(v[j] / 200) * W[67 + i, j]
        if s > bs:
            bs = s
            best = i
    return best + 1


@njit(cache=True)
def draw(row, u):
    s = 0.0
    for i in range(len(row)):
        s += row[i]
        if u < s:
            return i + 1
    return len(row)


@njit(cache=True)
def pick(k, a, b, c, h, rnd, u, W, MX):
    if k == 0:
        return a
    if k == 1:
        return a + int(u * (b - a + 1))
    if k == 2:
        return draw(MX[a], u)
    if k == 9:
        return net(h, rnd, u, W)
    if k == 8:
        return a + (rnd - 1) % b
    if k == 10:
        return 5 if h[6] >= 3 and u < 0.7 else 6
    if k == 11:
        if rnd == 1:
            return 2
        for i in range(1, 11):
            if h[i] == 0:
                return i
        for i in range(1, 11):
            if h[i] == 1:
                return i
        return 2
    if rnd == 1:
        return draw(MX[c], u)  # history bots open with a mix
    if k == 3:
        for i in range(a, b + 1):
            if h[i] == 0:
                return i
        return draw(MX[c], u)
    if k == 4:
        for i in range(a, b + 1):
            if h[i] <= 1:
                return i
        return a
    if k == 5 or k == 6:
        m = 99
        g = a
        for i in range(a, b + 1):
            if h[i] < m or (k == 6 and h[i] == m):
                m = h[i]
                g = i
        return g
    if k == 7:
        for i in range(1, 101):
            if h[i] == 1:
                return max(1, i + a)
        return draw(MX[c], u)
    if k == 12:
        if u < a / 100.0:
            for i in range(1, 12):
                if h[i] == 0:
                    return i
        return draw(MX[b], (u * 7919.0) % 1.0)
    if k == 13:
        t = 0.0
        p = np.zeros(b)
        for i in range(b):
            p[i] = np.exp(-h[i + 1] * a / 10.0) * MX[c, i] if i < MX.shape[1] else 0.0
            t += p[i]
        return draw(p / t, u) if t > 0 else 1
    if k == 14:
        g = 0
        for i in range(1, 30):
            if h[i] == 0:
                g += 1
                if g == a:
                    return i
        return 6
    if k == 15:
        return a if h[1] >= c else b
    if k == 17 or k == 18:  # uniform among numbers of a..b with count <= (1 or 0)
        m = 0
        for i in range(a, b + 1):
            m += h[i] <= (18 - k)
        if m == 0:
            return draw(MX[c], u)
        t = int(u * m)
        for i in range(a, b + 1):
            if h[i] <= (18 - k):
                if t == 0:
                    return i
                t -= 1
    if k == 19:  # one above the lowest gap
        for i in range(1, b + 1):
            if h[i] == 0:
                return i + a
        return 1
    if k == 20:  # most crowded of a..b (expects everyone to leave)
        m = -1
        g = a
        for i in range(a, b + 1):
            if h[i] > m:
                m = h[i]
                g = i
        return g
    if k == 21:  # below the last winner, uniformly
        for i in range(1, 101):
            if h[i] == 1:
                return 1 + int(u * max(a, i))
        return draw(MX[c], u)
    return 1


@njit(cache=True)
def sim(K, W, MX, shuf, seed, record):
    np.random.seed(seed)
    n = len(K)
    pay = np.zeros(n)
    wn = np.zeros(101)
    won = 0
    tot = 0
    m = round(n / 15.0)
    cntp = np.zeros((n, 101)) if record else np.zeros((1, 101))
    ix = np.arange(n)
    for s in range(shuf):
        for i in range(n - 1, 0, -1):
            j = np.random.randint(i + 1)
            ix[i], ix[j] = ix[j], ix[i]
        st = 0
        for r in range(m):
            en = (n * (r + 1)) // m
            h = np.zeros(101, np.int64)
            for rnd in range(1, 21):
                g = np.zeros(101, np.int64)
                pk = np.zeros(en - st, np.int64)
                for q in range(st, en):
                    i = ix[q]
                    p = pick(K[i, 0], K[i, 1], K[i, 2], K[i, 3], h, rnd, np.random.random(), W, MX)
                    p = min(100, max(1, p))
                    pk[q - st] = p
                    g[p] += 1
                    if record:
                        cntp[i, p] += 1
                tot += 1
                for v in range(1, 101):
                    if g[v] == 1:
                        won += 1
                        wn[v] += 1
                        for q in range(st, en):
                            if pk[q - st] == v:
                                pay[ix[q]] += 1
                        break
                h = g
            st = en
    return pay / (shuf * 20), wn / won, won / tot, cntp


def mixes():
    # 0 room opener, 1 Nash-like, 2 geometric .75, 3 geometric .6, 4 uniform1-3, 5 uniform1-5, 6 uniform1-6, 7 mid-heavy, 8 uniform 1-4, 9 low
    q = [0.75 ** np.arange(16), 0.6 ** np.arange(16)]
    M = [
        [0.17, 0.16, 0.13, 0.18, 0.14, 0.10, 0.06, 0.03, 0.02, 0.01],
        [0.126, 0.125, 0.122, 0.118, 0.112, 0.104, 0.093, 0.078, 0.059, 0.037, 0.018, 0.006, 0.002],
        q[0],
        q[1],
        [1] * 3,
        [1] * 5,
        [1] * 6,
        [0.05, 0.1, 0.15, 0.2, 0.2, 0.15, 0.1, 0.05],
        [1] * 4,
        [0.4, 0.3, 0.2, 0.1],
    ]
    O = np.zeros((len(M), 16))
    for i, r in enumerate(M):
        O[i, : len(r)] = np.array(r) / np.sum(r)
    return O


MX = mixes()
