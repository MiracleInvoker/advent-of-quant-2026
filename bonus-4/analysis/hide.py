"""Hide one bot's score and see what the refitted room predicts. python3 hide.py BOT SEED SECONDS, BOT: 0 return 3, 1 mine. The table used seeds 1 to 3 and 420 seconds."""

import sys, pickle, fit as F, numpy as np

k, seed, secs = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
src = open(F.__file__).read().replace("** 2 * [1, 1, 1, 1]).sum()", "** 2 * WT).sum()").replace("cache=True", "")
# also drop the fixed-number style row, which contains the winner
if k == 0:
    src = src.replace("[0.003, 0.004, 0.0015, 0.006, 0.001]", "[0.003, 9.0, 0.0015, 0.006, 0.001]").replace(
        "np.maximum(0, hi - 0.080)", "np.maximum(0, hi - 0.0852)"
    )
assert "WT" in src
ns = {"__name__": "x", "__file__": F.__file__, "WT": np.array([0.0 if i == k else 1.0 for i in range(4)])}
exec(compile(src, "x", "exec"), ns)
r = ns["fit"](seed, secs)
print("hide", k, seed, "err %.0f" % r[0], "refs 3/net/2nd/3rd", r[1][:4].round(4), "consts 2,4,5,6,7,8", r[1][4:].round(4), flush=True)
