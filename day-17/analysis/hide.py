"""Hide a published score, or start from other guesses about the players, then refit. python3 hide.py hide_winner|hide_me|prior_uniform|prior_high|prior_low SEED"""

import sys
import fit as F
from fit import *

mode, seed = sys.argv[1], int(sys.argv[2])
src = open(F.__file__).read()
if mode == "hide_winner":
    src = src.replace("+ abs(sc[iW] - tW) / 0.0004 ", "").replace("ex += max(0.0, tot[i] - tot[iW] + 0.002)", "ex += 0.0")
if mode == "hide_me":
    src = src.replace("e = abs(sc[iM] - tM) / 0.0004 + ", "e = ").replace("+ abs(r - 25) / 1.5", "")
D1 = "z = [lo, hi, an]"
if mode == "prior_uniform":
    src = src.replace(D1, "z = [an, an, an]")
if mode == "prior_high":
    src = src.replace(D1, "z = [hi, hi, an]")
if mode == "prior_low":
    src = src.replace(D1, "z = [lo, lo, an]")
if mode != "base":
    assert src != open(F.__file__).read()
ns = {"__name__": "x", "__file__": F.__file__}
exec(compile(src.replace("cache=True", ""), "x", "exec"), ns)
A, sc, e = ns["fit"](seed)
f = lambda h, ap, k: second(h, np.array(ap, np.int64), Fi, A, k, WW, G)
F53 = F1[iM]
hi = [f(53, [6, 8, h], iM) + F53 for h in range(1, 71)]
rk = lambda v: (np.delete(sc + F1, iM) > v).sum() + 1
print(
    mode,
    seed,
    "err %.1f" % e,
    "win2 %.4f (true %.4f)" % (sc[iW], C["winner"]["second"]),
    "me2 %.4f (true %.4f)" % (sc[iM], D["mine"]["record"]["s"]),
    "total51 %.3f rank %d | total14 %.3f rank %d | best %d" % (hi[50], rk(hi[50]), hi[13], rk(hi[13]), int(np.argmax(hi)) + 1),
    flush=True,
)
