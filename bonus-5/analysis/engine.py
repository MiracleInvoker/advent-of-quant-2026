"""Bonus round 5: the exact game, a loader for bot files and a parallel table of results.

Works in CPython and in PyPy (several times faster). Run this file to check the rules.
"""

import math
import os
import random
from multiprocessing import Pool
from pathlib import Path

COINS, BOXES = 2525, 100
HERE = Path(__file__).resolve().parent
ALLOWED = (abs, all, any, bool, enumerate, float, int, len, max, min, range, round, sorted, sum, zip)


def clean(x, coins):
    """The bid that counts, and whether the move failed: truncate floats, cap at the coins left, bad values bid 0."""
    if x.__class__ is not int:
        if not isinstance(x, (int, float)) or x != x or x in (math.inf, -math.inf):
            return 0, 1
        if x < 0:
            return 0, 1
        x = int(x)
    if x < 0:
        return 0, 1
    return (coins if x > coins else x), 0


def play(f, g, deck, log=None):
    """One game. Returns (canes f, canes g, ties, coins left f, coins left g, failed moves f, failed moves g)."""
    ca = cb = COINS
    ha, hb, oa, ob = [], [], [], []
    sa = sb = ties = fa = fb = last = 0
    for v in deck:
        pa, pb = (v if last == 1 else 0), (v if last == 2 else 0)
        try:
            x, bad = clean(f(pa, ca, ha, oa), ca)
        except Exception:
            x, bad = 0, 1
        fa += bad
        try:
            y, bad = clean(g(pb, cb, hb, ob), cb)
        except Exception:
            y, bad = 0, 1
        fb += bad
        if log is not None:
            log.append((v, last, x, y, ca, cb))
        ha.append([x, y])
        hb.append([y, x])
        if x > y:
            ca -= x
            sa += v
            oa.append(v)
            last = 1
        elif y > x:
            cb -= y
            sb += v
            ob.append(v)
            last = 2
        else:
            ties += 1
            last = 0
    return sa, sb, ties, ca, cb, fa, fb


def load(source):
    """Compile bot code with only the builtins the page allows, plus math."""
    names = {"__builtins__": {f.__name__: f for f in ALLOWED}, "math": math}
    exec(compile(source, "bot", "exec"), names)  # noqa: S102 - bots are our own saved files
    return names["strategy"]


def deck(seed):
    boxes = list(range(1, BOXES + 1))
    random.Random(seed).shuffle(boxes)
    return boxes


CACHE = {}


def job(args):
    """Play games seeds[0]..seeds[1]-1 between two bots given as source text. Returns sums and squares."""
    i, j, a, b, start, stop = args
    for s in (a, b):
        if s not in CACHE:
            CACHE[s] = load(s)
    f, g = CACHE[a], CACHE[b]
    t = [0.0] * 11
    for seed in range(start, stop):
        sa, sb, ties, ca, cb, fa, fb = play(f, g, deck(seed))
        for k, v in enumerate((sa, sb, sa * sa, sb * sb, ties, ca, cb, fa, fb, sa > sb, 1)):
            t[k] += v
    return i, j, t


def table(pairs, sources, games, start=0, chunk=20, workers=None):
    """{(i, j): sums} for each requested pair, spread over the CPU cores. The same decks are used for every pair."""
    jobs = [(i, j, sources[i], sources[j], s, min(s + chunk, start + games)) for s in range(start, start + games, chunk) for i, j in pairs]
    out = {}
    with Pool(workers or max(1, (os.cpu_count() or 2) - 2)) as pool:
        for i, j, t in pool.imap_unordered(job, jobs):
            old = out.get((i, j))
            out[(i, j)] = t if old is None else [x + y for x, y in zip(old, t)]
    return out


def check_rules():
    # the page's example: 30 beats 20 for a box of 64, then you peek at 9, bid 0 and lose it to 25
    log = []
    first = [64, 9, 50] + [v for v in range(1, 101) if v not in (64, 9, 50)]
    seen = []

    def me(peek, coins, bids, opened):
        seen.append((peek, coins, [list(b) for b in bids], list(opened)))
        return (30, 0)[len(bids)] if len(bids) < 2 else 0

    def other(peek, coins, bids, opened):
        if len(bids) == 2:
            assert (peek, coins, bids, opened) == (50, 2500, [[20, 30], [25, 0]], [9])
        return (20, 25)[len(bids)] if len(bids) < 2 else 0

    s = play(me, other, first, log)
    assert seen[0] == (0, 2525, [], []) and seen[1] == (9, 2495, [[30, 20]], [64])
    assert seen[2] == (0, 2495, [[30, 20], [0, 25]], [64]) and s[0] == 64 and s[1] == 9
    # ties: nobody pays, nobody opens, nobody peeks. Floats truncate, too-high bids are capped, bad values bid 0
    assert play(lambda *a: 25, lambda *a: 25.9, range(1, 101))[:5] == (0, 0, 100, 2525, 2525)
    assert play(lambda *a: 9999, lambda *a: 3, [7] + [1] * 99)[:4] == (7, 99, 0, 0)
    assert clean(37.9, 100) == (37, 0) and clean(-1, 100) == (0, 1) and clean(None, 9) == (0, 1) and clean(math.nan, 9) == (0, 1)
    assert sum(range(1, 101)) == 5050 == 2 * COINS


if __name__ == "__main__":
    check_rules()
    print("Rules and the page's example check out")
