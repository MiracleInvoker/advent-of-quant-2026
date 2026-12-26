"""Train the same 16-unit network on simulated rooms."""

import sys, pickle, glob
from fit import *

Z = np.load(HERE / "rooms.npz")  # the eight best fits from fit.py


@njit(cache=True)
def collect(K, W, MX, rooms, seed, size, explore, ref):
    np.random.seed(seed)
    n = len(K)
    N = rooms * 19
    X = np.zeros((N, 67), np.float32)
    Y = np.zeros((N, 8), np.float32)
    q = 0
    B = np.zeros((size, 4), np.int64)
    pk = np.zeros(size, np.int64)
    for r in range(rooms):
        for i in range(1, size):
            B[i] = K[np.random.randint(n)]
        h = np.zeros(101, np.int64)
        for rnd in range(1, 21):
            g = np.zeros(101, np.int64)
            for i in range(1, size):
                p = min(100, max(1, pick(B[i, 0], B[i, 1], B[i, 2], B[i, 3], h, rnd, np.random.random(), W, MX)))
                g[p] += 1
            if rnd > 1:
                gap = 0
                win = 0
                for i in range(8):
                    c = h[i + 1]
                    X[q, 6 * i + min(c, 5)] = 1
                    if c == 0 and gap == 0:
                        gap = 1
                        X[q, 48 + i] = 1
                    if c == 1 and win == 0:
                        win = 1
                        X[q, 56 + i] = 1
                X[q, 64] = 1
                X[q, 65] = h[1:].sum() - 15
                X[q, 66] = h[12:].sum()
                for k in range(1, 9):
                    if g[k] == 0:
                        ok = 1
                        for j in range(1, k):
                            if g[j] == 1:
                                ok = 0
                        Y[q, k - 1] = ok
                q += 1
            p = 1 + np.random.randint(8) if (rnd == 1 or np.random.random() < explore) else net(h, rnd, np.random.random(), ref)
            g[p] += 1
            h = g
    return X, Y


def train(Ks, seed, steps=2500, hid=16, W0=None):
    rng = np.random.default_rng(seed)
    W = rng.normal(0, 0.15, (76, 16)) if W0 is None else W0.copy() / 1.0
    A = W[:67].astype(np.float32)
    B = W[67:75].astype(np.float32)
    c = np.zeros(8, np.float32)
    prm = [A, B, c]
    m = [np.zeros_like(p) for p in prm]
    v = [np.zeros_like(p) for p in prm]
    t = 0
    cur = None
    for ph in range(3):  # explore first, then data gathered while following the current net
        XY = [
            collect(K, WF, MX, 2600 // len(Ks) + 1, seed * 100 + ph * 10 + j, 15, 1.0 if cur is None else 0.3, WF if cur is None else cur)
            for j, K in enumerate(Ks)
        ]
        X = np.vstack([a for a, _ in XY])
        Y = np.vstack([b for _, b in XY])
        for s in range(steps // 3):
            t += 1
            i = rng.integers(0, len(X), 3000)
            x, y = X[i], Y[i]
            hh = np.tanh(x @ A)
            z = hh @ B.T + c
            z -= z.max(1, keepdims=True)
            p = np.exp(z * 4)
            p /= p.sum(1, keepdims=True)  # sharpened softmax so argmax play matches
            ad = y - (p * y).sum(1, keepdims=True)
            gz = p * ad * 4 / len(x)
            gB = gz.T @ hh
            gA = x.T @ ((gz @ B) * (1 - hh * hh))
            gr = [gA, gB, gz.sum(0)]
            lr = 0.02 * (1 - t / steps) + 0.001
            for k in range(3):
                m[k] = 0.9 * m[k] + 0.1 * gr[k]
                v[k] = 0.999 * v[k] + 0.001 * gr[k] ** 2
                prm[k] += lr * (m[k] / (1 - 0.9**t)) / (np.sqrt(v[k] / (1 - 0.999**t)) + 1e-6)
        cur = (
            np.vstack(
                [
                    A * 200,
                    B,
                    c[None],
                ]
            )
            if 0
            else np.vstack([A * 200, B, np.r_[c, np.zeros(8)][None]]).astype(np.float64)
        )
    return cur


def pay(ref, W, K, seed, rooms=6000):
    # rooms' own copy of the submitted net keeps its weights: only the reference uses W
    return refsim2(K, np.array(ref), W, WF, MX, rooms, seed, 15)


@njit(cache=True)
def refsim2(K, ref, Wr, W, MX, rooms, seed, size):
    np.random.seed(seed)
    n = len(K)
    rp = 0
    hist = np.zeros(101)
    wh = np.zeros(101)
    B = np.zeros((size, 4), np.int64)
    pk = np.zeros(size, np.int64)
    for r in range(rooms):
        for q in range(1, size):
            B[q] = K[np.random.randint(n)]
        h = np.zeros(101, np.int64)
        for rnd in range(1, 21):
            g = np.zeros(101, np.int64)
            p0 = min(100, max(1, pick(ref[0], ref[1], ref[2], ref[3], h, rnd, np.random.random(), Wr, MX)))
            g[p0] += 1
            hist[p0] += 1
            for q in range(1, size):
                g[min(100, max(1, pick(B[q, 0], B[q, 1], B[q, 2], B[q, 3], h, rnd, np.random.random(), W, MX)))] += 1
            ok = g[p0] == 1
            if ok:
                for j in range(1, p0):
                    if g[j] == 1:
                        ok = False
            if ok:
                rp += 1
                wh[p0] += 1
            h = g
    return rp / (rooms * 20), hist / hist.sum(), wh / np.maximum(1, hist)


def pools():
    KS = [k.astype(np.int64) for k in Z["rooms"]]
    ad = [K[STY_ == 4] for K in KS]
    return KS, ad


STY_ = Z["style"]
