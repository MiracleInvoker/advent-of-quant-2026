"""Best reply to the rebuilt rooms, and where the gap to 1st came from. Run fit.py 1 ... fit.py 15 first."""

import pickle, glob, sys
from lib import *

R = sorted([pickle.load(open(f, "rb")) for f in glob.glob("fit_*.pkl")], key=lambda r: r[1])
AR = np.arange(100)
segs = [(1, 62), (63, 71), (72, 78), (79, 86), (87, 90), (91, 92), (93, 97), (98, 100)]
A = []
F = []
C = []
S = []
W = []
for r in R:
    E, H = ev(r[4])
    d = (E[AR, FIRST] - E[AR, MINE]) / 100
    A.append([d[a - 1 : b].sum() * 1e4 for a, b in segs])
    br = E.argmax(1)
    C.append([E.max(1).mean(), *br[[0, 61, 69, 79, 89, 99]]])
    fl = []
    for f in range(60, 92):
        b = np.maximum(MINE, f) * 0 + MINE
        b = b.copy()
        b[:62] = f
        b = np.maximum(b, f)
        fl.append(E[AR, b].mean())
    F.append(fl)
    # second moment
    P = r[4]
    n = 9
    cs = np.cumsum(P, 0)
    Eb = np.cumsum(cs, 1)
    Fb = Eb - cs
    dd = Eb - Fb
    with np.errstate(all="ignore"):
        HH = np.where(dd > 1e-12, (Eb**10 - Fb**10) / (10 * dd), Fb**9)
    HH = np.vstack([np.zeros(101), HH])
    v = np.arange(101)
    for tab_ in (MINE, FIRST):
        m1 = m2 = 0
        for i in range(100):
            b = tab_[i]
            p = np.diff(HH[:, b])
            V = np.maximum(v[1:], i + 1)
            m1 += (p * (V - b)).sum() / 100
            m2 += (p * (V - b) ** 2.0).sum() / 100
        S.append(np.sqrt(m2 - m1 * m1))
A = np.array(A)
print("segments", segs)
print("first-mine 1e-4 mean", A.mean(0).round(1))
print("min", A.min(0).round(1))
print("max", A.max(0).round(1))
print("total", A.sum(1).round(1))
print("x<=62 negative in", (A[:, 0] < 0).sum(), "of", len(A), " x<=78 negative in", (A[:, :3].sum(1) < 0).sum())
print("x<=78", A[:, :3].sum(1).mean(), " x>=79", A[:, 3:].sum(1).mean(), A[:, 3:].sum(1).min())
F = np.array(F)
print("floor sweep (rest of my table fixed):")
print({60 + i: round(float(m), 4) for i, m in enumerate(F.mean(0))})
print("best floors", (60 + F.argmax(1)))
C = np.array(C)
print("ceiling mean/min/max", C[:, 0].mean(), C[:, 0].min(), C[:, 0].max())
print("BR at x=1,62,70,80,90,100 median", np.median(C[:, 1:], 0))
print("sd per auction", np.mean(S), "se at 2M", np.mean(S) / np.sqrt(2e6), "gap/SE", 0.001976 / (np.mean(S) / 1000))
np.save("floor.npy", F)
np.save("seg.npy", A)
