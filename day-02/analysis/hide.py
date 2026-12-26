"""Hide one known score and see what the refitted room predicts. python3 hide.py PLAN SEED, PLAN: 0 mine, 1 organisers' best, 2 the winner, 3 best without Asia"""

import sys, fit as F, numpy as np

k, seed = int(sys.argv[1]), int(sys.argv[2])
# hide reference k (0 mine,1 page best,2 night's winner,3 other best): drop from the energy
src = (
    open(F.__file__)
    .read()
    .replace("np.abs(sc - TG).sum() * 1.0", "(np.abs(sc - TG) * WT).sum()")
    .replace("@njit(cache=True)\ndef anneal", "WT = np.array([%s])\n\n@njit\ndef anneal" % ",".join("0.0" if i == k else "1.0" for i in range(4)))
    .replace("cache=True", "")
)
ns = {"__name__": "x", "__file__": F.__file__}
exec(compile(src, "x", "exec"), ns)
X, e, sc = ns["go"](seed)
v = lambda p: ns["val"](np.array(p, np.int64), X) / 582 * 100
print(
    "hide",
    k,
    seed,
    "err %.0f" % e,
    "predicted %.1f true %.1f" % (sc[k] / 582 * 100, ns["TG"][k] / 582 * 100),
    "| 73 %.1f 67 %.1f 79 %.1f nosnipe %.1f" % (v([6, 6, 11, 1, 1, 2, 73]), v([7, 7, 14, 1, 1, 3, 67]), v([5, 5, 8, 1, 1, 1, 79]), v([6, 6, 15, 0, 0, 0, 73])),
    flush=True,
)
