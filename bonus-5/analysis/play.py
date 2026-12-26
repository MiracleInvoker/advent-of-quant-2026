"""Play everyone against everyone, then every variant against the pool. Much faster under PyPy: pypy3 play.py GAMES"""

import json
import sys

import engine
import pool
from variants import V


def save(path, **data):
    with open(path, "w") as f:
        json.dump(data, f)


if __name__ == "__main__":
    engine.check_rules()
    games = int(sys.argv[1])
    rules = {**pool.pool(), **pool.strangers()}
    bots = {**rules, **{k: ("ours" if k == "ours" else "real", V[k]) for k in ("ours", "real1", "real3")}}
    names = list(bots)
    src = {k: bots[k][1] for k in names}
    table = engine.table([(a, b) for i, a in enumerate(names) for b in names[i:]], src, games, start=70000, chunk=2)
    save("table.json", names=names, kind={k: bots[k][0] for k in names}, games=games, rows=[[a, b, r] for (a, b), r in table.items()])
    src.update({"v:" + k: s for k, s in V.items()})
    table = engine.table([("v:" + v, k) for v in V for k in rules], src, games, start=90000, chunk=20)
    save("rows.json", games=games, rows=[[a, b, r] for (a, b), r in table.items()])
