"""Boxes won, price paid and canes per box when the top three meet: pypy3 boxes.py [GAMES]"""

import sys

import engine
from variants import V

if __name__ == "__main__":
    games = int(sys.argv[1]) if len(sys.argv) > 1 else 120
    for a, b in (("ours", "real1"), ("ours", "real3"), ("real1", "real3")):
        f, g = engine.load(V[a]), engine.load(V[b])
        won, paid, canes = [0, 0], [0, 0], [0, 0]
        for seed in range(500000, 500000 + games):
            log = []
            engine.play(f, g, engine.deck(seed), log)
            for box, _, x, y, _, _ in log:
                if x != y:
                    k = int(y > x)
                    won[k] += 1
                    paid[k] += max(x, y)
                    canes[k] += box
        for k, name in enumerate((a, b)):
            print("%s v %s | %-5s %.0f boxes a game, %.1f coins and %.1f canes a box" % (a, b, name, won[k] / games, paid[k] / won[k], canes[k] / won[k]))
