"""Hide one of the three known scores, reweight the bots without it, and see what the rooms predict. python3 hide.py"""

import ablation as A
import numpy as np

src = open(A.__file__).read().split("if __name__")[0]
old = "[25, 15, 15, 40, 40]"
assert src.count(old) == 1
for name, sigma in (("nothing", old), ("mine", "[25e6, 15, 15, 40, 40]"), ("1st", "[25, 15e6, 15, 40, 40]"), ("3rd", "[25, 15, 15e6, 40, 40]")):
    ns = {"__name__": "x", "__file__": A.__file__}
    exec(src.replace(old, sigma), ns)
    got = np.array([f[2] for f in ns["fits"]()[:30]])
    print("hide %-8s mine, 1st, 3rd, average, median:" % name, got.mean(0).round(0), "real:", ns["tgt"])
