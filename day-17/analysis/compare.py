"""What each second height was worth in the rebuilt rooms. Run fit.py 0 ... fit.py 14 first."""

import pickle, glob
from fit import *

R = [pickle.load(open(f, "rb")) for f in sorted(glob.glob("fit_*.pkl"))]


def sc2(h, ap, A, skip):
    return second(h, np.array(ap, np.int64), Fi, A, skip, WW, G)


def tot(first, ap, A, skip=iM):
    return F1h[first] + sc2(first, ap, A, skip)


F1h = {h: vs_room(np.array([[h, 1, 1, 1]]), np.c_[np.delete(Fi, iM), np.ones((n - 1, 3), int)])[0, 0] for h in range(1, 80)}
base = [tot(53, [6, 8, 51], A) for A, _, _ in R]
print("mine", np.mean(base))
print("after-high sweep, gain over 51:")
S = np.array([[tot(53, [6, 8, h], A) - tot(53, [6, 8, 51], A) for h in range(1, 71)] for A, _, _ in R])
np.save("hi.npy", S)
for h in (5, 8, 10, 12, 14, 16, 20, 25, 30, 35, 40, 45, 48, 50, 51, 52, 53, 55, 60):
    print(h, round(S[:, h - 1].mean(), 4), S[:, h - 1].min().round(4), S[:, h - 1].max().round(4))
print("best after-high", S.argmax(1) + 1)
Lw = np.array([[tot(53, [h, 8, 51], A) - tot(53, [6, 8, 51], A) for h in range(1, 71)] for A, _, _ in R])
Md = np.array([[tot(53, [6, h, 51], A) - tot(53, [6, 8, 51], A) for h in range(1, 71)] for A, _, _ in R])
np.save("lo.npy", Lw)
np.save("mi.npy", Md)
print(
    "best after-low",
    Lw.argmax(1) + 1,
    Lw.max(1).mean(),
    "11:",
    Lw[:, 10].mean(),
    " best after-mid",
    Md.argmax(1) + 1,
    Md.max(1).mean(),
    "12:",
    Md[:, 11].mean(),
)


def cmp(name, f, ap):
    v = np.array([tot(f, ap, A) for A, _, _ in R])
    rk = [(np.delete(sc + F1, iM) > x).sum() + 1 for (A, sc, _), x in zip(R, v)]
    print("%-34s %.3f [%.3f %.3f] place %d (%d-%d)" % (name, v.mean(), v.min(), v.max(), np.median(rk), min(rk), max(rk)))


cmp("mine 53|6,8,51", 53, [6, 8, 51])
cmp("53|6,8,14", 53, [6, 8, 14])
cmp("53|11,12,51", 53, [11, 12, 51])
cmp("53|11,12,14", 53, [11, 12, 14])
cmp("56|6,8,51", 56, [6, 8, 51])
cmp("56|11,12,14 (copy of winner)", 56, [11, 12, 14])
cmp("56|11,12,51", 56, [11, 12, 51])
# chance of each place, and second flight by place and by fog
pl = np.zeros(3)
k = 0
for o in range(n):
    if o != iM:
        pl += WW[53, Fi[o]].sum(1)
        k += 1
print("P(low,mid,high|53)", pl / k)
rng = np.random.default_rng(0)


def mc(ap, f=53, N=400000):
    A, _, _ = R[mcr]
    ix = rng.integers(0, n - 1, (N, 2))
    ok = ix[:, 0] != ix[:, 1]
    ix = ix[ok]
    ix = ix + (ix >= iM)
    H = np.c_[np.full(len(ix), f), Fi[ix[:, 0]], Fi[ix[:, 1]]] + rng.random((len(ix), 3)) * 0.5
    rk = H.argsort(1).argsort(1)
    h = np.c_[np.array(ap)[rk[:, 0]], A[ix[:, 0], rk[:, 1]], A[ix[:, 1], rk[:, 2]]] + rng.random((len(ix), 3)) * 0.5
    return rk[:, 0], h


mcr = 0
bins = [(1, 13), (14, 50), (51, 100)]
for nm, ap in (("stay 51", [6, 8, 51]), ("duck 14", [6, 8, 14])):
    res = []
    for mcr in range(len(R)):
        rk, h = mc(ap)
        h = h[rk == 2]
        fl = np.floor(h)
        row = []
        cs = np.arange(1, 101)
        p = np.zeros(100)
        for c in cs:
            al = fl <= c
            p[c - 1] = (al[:, 0] * (2 - (al[:, 1] & (h[:, 1] > h[:, 0])) - (al[:, 2] & (h[:, 2] > h[:, 0])))).mean()
        res.append(
            [p.mean()]
            + [p[a - 1 : b].sum() / 100 for a, b in bins]
            + [(fl[:, 1:] > 51).any(1).mean(), (fl[:, 1:] <= 14).mean(), ((fl[:, 1:] > 14) & (fl[:, 1:] < 51)).mean()]
        )
    print(
        nm,
        "given highest: avg second-flight, contribution fog 1-13,14-50,51-100, P(someone above 51), share opp <=14, share 15..50",
        np.mean(res, 0).round(3),
    )
