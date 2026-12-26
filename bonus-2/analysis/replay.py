"""Snowball truce: play actual submissions and one-change variants against a room of templates weighted to the page's style counts."""

from pathlib import Path

HERE = Path(__file__).resolve().parent
import re, sys, math, random
from multiprocessing import Pool

t = open(HERE.parent / "README.md").read()
B = [b for b in re.findall(r"```python\n(.*?)```", t, re.S) if "def strategy(mine, theirs)" in b]
ex, T1, T2, T3, ME = B


def load(s):
    ns = {"math": math}
    exec(s, ns)
    return ns["strategy"]


C = {
    "mine": ME,
    "#1": T1,
    "#2": T2,
    "#3": T3,
    "mine, throw from n>=47": ME.replace("if n >= 48:", "if n >= 47:"),
    "mine, throw from n>=46": ME.replace("if n >= 48:", "if n >= 46:"),
    "mine, throw from n>=49": ME.replace("if n >= 48:", "if n >= 49:"),
}
i = ME.index("    # Lock into Throw")
j = ME.index("    # Passive exploitation")
k = ME.index("    return 1 if (st == 1 or sm == 0) else 0")
C["mine, no lock-in rules"] = ME[:i] + ME[j:]
C["mine, no exploitation rule"] = ME[:j] + ME[k:]
C["mine, state machine only"] = ME[:i] + ME[k:]


def tft(end, extra=""):
    return f"def strategy(mine, theirs):\n    n = len(mine)\n    if n >= {end}:\n        return 0\n    if n == 0:\n        return 1\n{extra}    return theirs[-1]\n"


for e in (50, 48, 47, 46):
    C[f"plain tit-for-tat, throw n>={e}"] = tft(e)
# forgive own slips: contrite TFT in 3 lines
C["contrite TFT, throw n>=47"] = tft(47, "    if n >= 2 and mine[-2] == 0 and theirs[-2] == 1:\n        return 1\n")


def tmpl():
    R = []  # (weight, source)

    def add(w, s):
        R.append((w, s))

    H = "def strategy(mine, theirs):\n    n = len(mine)\n    if n >= %d:\n        return 0\n    if n == 0:\n        return 1\n"
    ends = [(50, 0.31), (49, 0.30), (48, 0.24), (47, 0.10), (45, 0.05)]
    add(14, "def strategy(mine, theirs):\n    return 0\n")
    add(4, "def strategy(mine, theirs):\n    return 1\n")
    for e, p in ends:
        for w, body in (
            (44, "    return theirs[-1]\n"),
            (15, "    if n >= 2 and mine[-2] == 0 and theirs[-2] == 1:\n        return 1\n    return theirs[-1]\n"),
            (
                15,
                "    if n >= 2 and sum(theirs[-6:]) <= 1:\n        return 0\n    if theirs[-1] == 1:\n        return 1\n    return 1 if mine[-1] == 0 else 0\n",
            ),
        ):
            add(w * p, H % e + body)
        for w, body in (
            (70, "    return 0 if n >= 2 and theirs[-1] == 0 and theirs[-2] == 0 else 1\n"),
            (30, "    return 0 if sum(theirs[-4:]) <= min(n, 4) - 2 else 1\n"),
            (30, "    return 0 if (n - sum(theirs)) * 4 > n + 3 else 1\n"),
            (18, "    return 0 if sum(theirs[-3:]) == 0 else 1\n"),
            (18, "    if (n - sum(theirs)) * 3 > n + 6:\n        return 0\n    return 0 if n >= 2 and theirs[-1] == 0 and theirs[-2] == 0 else 1\n"),
        ):
            add(w * p, H % e + body)
        for w, body in (
            (5, "    return 0 if sum(theirs) < n - 3 else 1\n"),
            (3, "    return 0 if 0 in theirs else 1\n"),
            (2, "    return 0 if sum(theirs) < n - 6 else 1\n"),
        ):
            add(w * p, H % e + body)
        for w, body in (
            (
                14,
                "    if n in (6, 7) and sum(theirs) >= n - 1:\n        return 0\n    if n >= 9 and theirs[7] == 1 and theirs[8] == 1:\n        return n % 2\n    return theirs[-1]\n",
            ),
            (14, "    if n % 10 == 9:\n        return 0\n    return theirs[-1]\n"),
            (12, "    return 1 if mine[-1] == theirs[-1] else 0\n"),
            (12, "    if n % 7 == 5:\n        return 0\n    return 0 if theirs[-1] == 0 and mine[-1] == 1 else 1\n"),
            (10, "    if n < 3:\n        return 0\n    return theirs[-1]\n"),
        ):
            add(w * p, H % e + body)
    return R


PAY = {(1, 1): 3, (1, 0): 0, (0, 1): 5, (0, 0): 1}


def match(f, g, rng):
    a = []
    b = []
    s = u = 0
    for r in range(50):
        x = int(round(f(a, b)))
        y = int(round(g(b, a)))
        if rng.random() < 0.05:
            x = 1 - x
        if rng.random() < 0.05:
            y = 1 - y
        a.append(x)
        b.append(y)
        s += PAY[x, y]
        u += PAY[y, x]
    return s / 50, u / 50


def job(a):
    name, games = a
    f = load(C[name]) if name in C else load(name)
    R = tmpl()
    tot = 0
    W = 0
    v = 0
    for q, (w, s) in enumerate(R):
        g = load(s)
        rng = random.Random(q)
        xs = [match(f, g, rng)[0] for _ in range(games)]
        m = sum(xs) / games
        tot += w * m
        W += w
        v += w * w * sum((x - m) ** 2 for x in xs) / games / games
    return name, tot / W, math.sqrt(v) / W


if __name__ == "__main__":
    with Pool(15) as p:
        for n, m, s in sorted(p.imap_unordered(job, [(n, 150) for n in C], chunksize=1), key=lambda r: -r[1]):
            print("%-36s %.4f +- %.4f" % (n, m, s))
        R = tmpl()
        lab = [("always throw", 0, 1), ("always keep", 1, 2)]
        res = p.map(job, [(s, 25) for w, s in R])
        G = {}
        kinds = ["AT", "AK"] + ["TFT"] * 0
        for e in range(5):
            kinds += ["tft"] * 3 + ["lets one go"] * 5 + ["grudger"] * 3 + ["throws first"] * 5
        for kd, (w, s), r in zip(kinds, R, res):
            G.setdefault(kd, [0, 0])
            G[kd][0] += w * r[1]
            G[kd][1] += w
        print({k: (round(a / b, 3), round(b)) for k, (a, b) in G.items()}, "real: AT 1.519 AK 2.406 tft 2.732 one-go 2.614 grudger 2.469 first 2.448")
