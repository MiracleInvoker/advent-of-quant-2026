"""Hide one of the top three payoffs and see what the refitted room predicts. python3 hide.py PLACE SEED, PLACE: 0 first, 1 mine, 2 third (about two minutes)"""

import sys, fit as F, numpy as np

k, seed = int(sys.argv[1]), int(sys.argv[2])
src = (
    open(F.__file__)
    .read()
    .replace("(np.abs((t - tgt) / 0.0006)).sum()", "(np.abs((t - tgt) / 0.0006) * WT).sum()")
    .replace("+ (np.abs((t[0] - t[1]) - 0.00198) / 0.0006)", "")
)
src = src.replace("+ np.maximum(0, pl - 0.5000).sum() / 0.004", "+ np.maximum(0, pl - 0.5048).sum() / 0.004")
ns = {"__name__": "x", "__file__": F.__file__, "WT": np.array([0.0 if i == k else 1.0 for i in range(3)])}
exec(compile(src, "x", "exec"), ns)
r = ns["fit"](seed)
t = r[2][0]
E, _ = ns["ev"](r[4])
a = np.arange(100)
FI, MI = ns["FIRST"], ns["MINE"]
d = (E[a, FI] - E[a, MI]) * 100
f80 = np.maximum(MI, 80)
print(
    "hide",
    k,
    seed,
    "err %.1f" % r[1],
    "pred %.4f true %.4f" % (t[k], [0.504821, 0.502845, 0.5001][k]),
    "| <=82 %.0f 85-92 %.0f 98+ %.0f | floor80 %.4f mine %.4f" % (d[:82].sum(), d[84:92].sum(), d[97:].sum(), E[a, f80].mean(), E[a, MI].mean()),
    flush=True,
)
