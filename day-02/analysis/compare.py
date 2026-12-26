"""Score variants of my split in the rebuilt rooms. Run fit.py 1 ... fit.py 8 first."""

import pickle, glob
from fit import *

R = [pickle.load(open(f, "rb")) for f in glob.glob("fit_*.pkl")]
C = {
    "mine": [6, 6, 11, 1, 1, 2, 73],
    "mine without snipes 6,6,15,0,0,0,73": [6, 6, 15, 0, 0, 0, 73],
    "5+1 coalition, no snipes 6,0,0,21,0,0,73": [6, 0, 0, 21, 0, 0, 73],
    "5+1, one each": [5, 0, 0, 20, 1, 1, 73],
    "page best": [5, 0, 0, 18, 2, 2, 73],
    "Asia 67": [7, 7, 14, 1, 1, 3, 67],
    "Asia 79": [5, 5, 8, 1, 1, 1, 79],
    "mine, 2 on N.America": [6, 6, 10, 1, 2, 2, 73],
}
for k, p in C.items():
    a = np.array([val(np.array(p, np.int64), X) / 582 * 100 for X, _, _ in R])
    print("%-44s %.1f [%.1f %.1f]" % (k, a.mean(), a.min(), a.max()))
p = np.array(C["mine"], np.int64)
q = np.array(C["page best"], np.int64)
for nm, z in (("mine", p), ("best", q)):
    a = []
    for X, _, _ in R:
        w = z[None] > X
        a.append([*(w.mean(0) * 100).round(1)])
    print(nm, "region win %", np.mean(a, 0).round(1))
