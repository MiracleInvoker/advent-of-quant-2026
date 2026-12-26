"""The real top three, and my bot with one part removed at a time."""

import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOP = re.findall(r"```python\n(.*?)```", (HERE.parent / "README.md").read_text(), re.S)[1:4]  # 1st, 2nd (mine), 3rd
O = TOP[1]


def rep(s, *ab):
    for a, b in ab:
        assert s.count(a) >= 1, (a, s.count(a))
        s = s.replace(a, b)
    return s


V = {"ours": O, "real1": TOP[0], "real3": TOP[2]}
V["fixed coin price"] = rep(
    O, ("lam = mu * 17 * rho ** (-0.75)", "lam = avg / 50.5 / 25.25 * 17"), ("mu = mu * 11.5 * rho ** (-0.4)", "mu = avg / 50.5 / 25.25 * 11.5")
)
V["price ignores purse ratio"] = rep(O, ("mu * 17 * rho ** (-0.75)", "mu * 17"), ("mu * 11.5 * rho ** (-0.4)", "mu * 11.5"))
V["ignore cost of rival's coins"] = rep(O, ("mu = mu * 11.5 * rho ** (-0.4)", "mu = 0"))
V["one reference: their share"] = rep(O, ("for j in range(6):", "for j in range(1):"))
V["one reference: flat bids"] = rep(O, ("for j in range(6):", "for j in range(1, 2):"))
V["three references"] = rep(O, ("for j in range(6):", "for j in range(3):"))
V["no looseness"] = rep(O, ("loose = avg * looseness(marks)", "loose = 0"))
V["no learner model"] = rep(O, ("if len(tries) > 2 and", "if len(tries) > 999 and"))
V["no copier discount"] = rep(O, ("0.2 * lam * (one + two) * x", "0"))
V["ignore opened boxes"] = rep(O, ("avg = (5050 - sum(opened) - peek) / max(1, 100 - len(opened) - (peek > 0))", "avg = 50.5"))
V["no safety margin"] = rep(O, ("1 + (var >= 0.64) + (var >= 1.85)", "1"))
V["peek worth fixed at 20"] = rep(O, ("edge = (know * edge + 35) / (know + 1.75)", "edge = 20"))
V["open 44"] = rep(O, ("return 35", "return 44"))
V["last four removed together"] = rep(
    O,
    ("loose = avg * looseness(marks)", "loose = 0"),
    ("0.2 * lam * (one + two) * x", "0"),
    ("avg = (5050 - sum(opened) - peek) / max(1, 100 - len(opened) - (peek > 0))", "avg = 50.5"),
    ("edge = (know * edge + 35) / (know + 1.75)", "edge = 20"),
)
