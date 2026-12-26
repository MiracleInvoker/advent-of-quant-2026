"""Head to head between the real top three: pypy3 duel.py [GAMES]. The writeup used 6000, which takes about two minutes."""

import sys

import engine
from variants import V

if __name__ == "__main__":
    src = dict(V)
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 1500
    D = engine.table([("ours", "real1"), ("ours", "real3"), ("real1", "real3")], src, n, start=200000, chunk=100)
    for (a, b), r in D.items():
        se = lambda s, q: ((q / n - (s / n) ** 2) / n) ** 0.5
        print(
            a,
            b,
            "%.0f +- %.0f v %.0f +- %.0f; %s wins %.1f%%; ties %.1f; coins left %.0f %.0f"
            % (r[0] / n, se(r[0], r[2]), r[1] / n, se(r[1], r[3]), a, 100 * r[9] / n, r[4] / n, r[5] / n, r[6] / n),
        )
