"""Fixed numbers and the submitted network in the fitted rooms. python3 compare.py const | pools | tr0..tr7"""

import sys
from train import *

part = sys.argv[1]
KS, ad = pools()
if part == "const":
    P = np.array([[pay((0, k, 0, 0), WF, K, 11 + i)[0] for k in range(1, 13)] for i, K in enumerate(KS)])
    print("const 1..12 mean", P.mean(0).round(4))
    print("best const per room", P.argmax(1) + 1)
    r = [pay((9, 0, 0, 0), WF, K, 50 + i) for i, K in enumerate(KS)]
    print(
        "NET",
        np.mean([x[0] for x in r]).round(4),
        "picks 1-8",
        np.mean([x[1][1:9] for x in r], 0).round(3),
        "win rate by pick",
        np.mean([x[2][1:9] for x in r], 0).round(3),
    )
    np.save("const.npy", P)
    np.save("netpick.npy", np.array([x[1][1:9] for x in r]))
if part == "pools":
    for nm, sel in (
        ("adaptive only", lambda s: s == 4),
        ("random only", lambda s: s == 2),
        ("constants only", lambda s: (s == 0) | (s == 1)),
        ("no adaptive", lambda s: s != 4),
        ("all", lambda s: s >= 0),
    ):
        a = np.array(
            [
                [pay((9, 0, 0, 0), WF, K[sel(STY_)], 70 + i, 3000)[0]]
                + [pay((0, k, 0, 0), WF, K[sel(STY_)], 80 + i, 3000)[0] for k in (3, 4, 5, 6, 7)]
                for i, K in enumerate(KS)
            ]
        )
        print("%-16s NET %.4f | 3,4,5,6,7:" % (nm, a[:, 0].mean()), a[:, 1:].mean(0).round(4))
if part.startswith("tr"):
    s = int(part[2:])
    src = [KS[i] for i in range(8) if i != s]
    out = []
    for nm, tr in (
        ("trained on adaptive only", [ad[i] for i in range(8) if i != s]),
        ("trained on realistic rooms (this one held out)", src),
        ("trained on THIS room", [KS[s]]),
    ):
        W1 = train(tr, s + 1)
        own = np.mean([pay((9, 0, 0, 0), W1, k, 300 + j, 1500)[0] for j, k in enumerate(tr[:4])])
        bc = max(np.mean([pay((0, c, 0, 0), WF, k, 300 + j, 1500)[0] for j, k in enumerate(tr[:4])]) for c in range(1, 9))
        x = pay((9, 0, 0, 0), W1, KS[s], 500, 8000)
        out.append((nm, own, bc, x[0], x[1][1:9]))
    c = [pay((0, k, 0, 0), WF, KS[s], 500, 8000)[0] for k in range(1, 10)]
    pickle.dump((out, c), open(f"tr_{s}.pkl", "wb"))
