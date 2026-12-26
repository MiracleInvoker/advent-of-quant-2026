"""Gift tag bluff: actual submissions and stripped versions against rooms of simple bidders fitted to the page."""

from pathlib import Path

HERE = Path(__file__).resolve().parent
import re, math, random, sys
from multiprocessing import Pool

t = open(HERE.parent / "README.md").read()
B = [b for b in re.findall(r"```python\n(.*?)```", t, re.S) if "def strategy" in b]
ex, T1, T2, T3, ME = B


def load(s):
    ns = {"math": math}
    exec(s, ns)
    return ns["strategy"]


C = {"mine": ME, "#1 int(55+0.45x)": T1, "#2": T2, "#3": T3}
i = ME.index("    jumped =")
j = ME.index("    if x <= 44:")
C["mine, no jump check"] = ME[:i] + ME[j:]
k = ME.index("    if x <= 44:")
l = ME.index("    if b < t:")
C["mine, steps replaced by int(55+0.45x)"] = ME[:k] + "    t = int(55 + 0.45 * x)\n" + ME[l:]
for a, b in ((0, 30), (31, 44), (45, 55), (56, 70), (71, 88), (89, 98)):
    C[f"mine, line only for tags {a}-{b}"] = ME[:l] + f"    if {a} <= x <= {b}:\n        t = int(55 + 0.45 * x)\n" + ME[l:]


def lim(expr, op="1", jump="bid + 1"):
    return f"def strategy(x, bids):\n    bid = bids[-1] if bids else 0\n    if not bids:\n        return {op}\n    lim = {expr}\n    if bid < lim:\n        return min(100, max(bid + 1, int({jump})))\n    return 0\n"


def room(rng):
    R = []

    def n(k, mk):
        for _ in range(k):
            R.append(mk())

    J = lambda e: (rng.choice(["1"] * 8 + ["x // 2", "max(1, x // 4)", "20"]), rng.choice(["bid + 1"] * 9 + ["(bid + lim) / 2", "lim"]))

    def f(e):
        o, jj = J(e)
        return lim(e, o, jj)

    n(14, lambda: f(str(rng.randint(35, 75))))
    n(4, lambda: f(f"x * {rng.uniform(0.6, 0.9):.2f}"))
    n(38, lambda: f(rng.choice(["x", "x", "x", "x - 1", "x + 1"])))
    n(16, lambda: f(f"x + (100 - x) * {rng.uniform(0.08, 0.2):.2f} * (1 - x / 130)"))
    n(
        98,
        lambda: f(
            rng.choice(
                [
                    f"50 + x * x / 200 + {rng.randint(-4, 4)}",
                    f"max(50, x) + {rng.randint(0, 5)}",
                    f"{rng.randint(42, 54)} + {rng.uniform(0.42, 0.56):.2f} * x",
                ]
            )
        ),
    )
    n(
        134,
        lambda: f(
            rng.choice(
                [
                    f"50 + x * x / 200 + {rng.randint(5, 14)}",
                    f"{rng.randint(53, 66)} + {rng.uniform(0.3, 0.46):.2f} * x",
                    f"(100 + x) // 2 + {rng.randint(0, 6)}",
                    f"max({rng.randint(58, 75)}, x + {rng.randint(2, 8)})",
                ]
            )
        ),
    )
    return R, ["blind"] * 14 + ["below"] * 4 + ["at"] * 38 + ["between"] * 16 + ["fair"] * 98 + ["past"] * 134


def cl(v, b, op):
    try:
        v = int(v)
    except Exception:
        v = 0
    if op:
        return max(1, min(100, v))
    return v if b < v <= 100 else 0


def game(f, g, x, y):  # f opens; returns f's canes
    s = [cl(f(x, []), 0, 1)]
    X = max(x, y)
    w = 1
    while True:
        b = s[-1]
        if b >= 100:
            v = 0
        else:
            v = cl((g(y, s) if w else f(x, s)), b, 0)
        if v == 0:  # caller sells at b to the last bidder
            last_f = w == 1
            return (X - b) if last_f else (b - X)
        s.append(v)
        w ^= 1


def job(a):
    src, seed = a
    R, K = room(random.Random(seed))
    f = load(src)
    rng = random.Random(99)
    tot = 0
    by = {}
    tg = [0] * 5
    tn = [0] * 5
    P = [(rng.randint(1, 100), rng.randint(1, 100)) for _ in range(40)]
    for q, s in enumerate(R):
        g = load(s)
        z = 0
        for x, y in P:
            for xx, yy in ((x, y), (y, x)):
                r = game(f, g, xx, yy) - game(g, f, yy, xx)
                z += r
                h = min(4, (xx - 1) // 20)
                tg[h] += r
                tn[h] += 2
        z /= 4 * len(P)
        tot += z
        by.setdefault(K[q], []).append(z)
    return src, seed, tot / len(R), {k: sum(v) / len(v) for k, v in by.items()}, [a / b for a, b in zip(tg, tn)]


if __name__ == "__main__":
    S = 5
    with Pool(15) as p:
        O = p.map(job, [(s, r) for s in C.values() for r in range(S)], chunksize=1)
    base = [o for o in O if o[0] == ME]
    for n, s in C.items():
        v = [o for o in O if o[0] == s]
        d = [a[2] - b[2] for a, b in zip(v, base)]
        print(
            "%-40s %.3f  vs mine %+.3f (min %+.3f max %+.3f)" % (n, sum(o[2] for o in v) / S, sum(d) / S, min(d), max(d)),
            {k: round(sum(o[3][k] for o in v) / S, 1) for k in v[0][3]} if n[:2] in ("mi", "#1") and "only" not in n else "",
            [round(sum(o[4][q] for o in v) / S, 1) for q in range(5)] if "only" not in n else "",
        )
