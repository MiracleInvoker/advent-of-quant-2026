"""Hold out whole families of adaptive bots: train on rooms whose readers all come from one side, play in rooms whose readers come from the other."""

import sys  # python3 holdout.py 0 ... 14
from train import *

s = int(sys.argv[1])
KS, _ = pools()
rng = np.random.default_rng(s)
FAM = [{3, 4, 14, 19, 12, 11}, {5, 6, 13, 10}, {17, 18, 20, 21, 7, 15}]  # gap chasers | crowd counters | mixed/contrarian
FAM = FAM


def swap(K, keep):
    K = K.copy()
    a = np.flatnonzero(STY_ == 4)
    kin = K[:, 0]
    good = [i for i in a if kin[i] in keep]
    bad = [i for i in a if kin[i] in set().union(*FAM) and kin[i] not in keep]
    K[bad] = K[rng.choice(good, len(bad))]
    return K


out = []
tr = [KS[i] for i in range(8) if i != s % 8]
for f in range(3):
    others = set().union(*[FAM[j] for j in range(3) if j != f])
    Tr = [swap(K, others) for K in tr]
    Te = swap(KS[s % 8], FAM[f])
    W1 = train(Tr, s * 7 + f + 1)
    seen = np.mean([pay((9, 0, 0, 0), W1, k, 900 + j, 1500)[0] for j, k in enumerate(Tr[:4])])
    cs = np.mean([[pay((0, c, 0, 0), WF, k, 900 + j, 1500)[0] for c in range(1, 10)] for j, k in enumerate(Tr[:4])], 0)
    new = pay((9, 0, 0, 0), W1, Te, 901, 5000)[0]
    sub = pay((9, 0, 0, 0), WF, Te, 901, 5000)[0]
    ct = [pay((0, c, 0, 0), WF, Te, 901, 5000)[0] for c in range(1, 10)]
    out.append([seen, cs.max(), new, ct[int(cs.argmax())], ct[2], max(ct), sub])
pickle.dump(np.array(out), open(f"fam_{s}.pkl", "wb"))
