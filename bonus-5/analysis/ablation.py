"""Fit rooms to the page's five numbers, then weigh every ablation and the gap to #1 and #3 in those rooms."""

import gzip
import json
from pathlib import Path

import numpy as np


def saved(name):
    """A fresh run from play.py if there is one, otherwise the saved results behind the writeup (these include the LLM rivals)."""
    p = Path(__file__).with_name(name)
    return json.load(open(p)) if p.exists() else json.load(gzip.open(f"{p}.gz"))


t = saved("table.json")
N, g = t["names"], t["games"]
n = len(N)
ix = {k: i for i, k in enumerate(N)}
M = np.zeros((n, n))
Va = M.copy()
for a, b, r in t["rows"]:
    i, j = ix[a], ix[b]
    M[i, j], M[j, i] = r[0] / g, r[1] / g
    Va[i, j], Va[j, i] = max(0, r[2] / g - M[i, j] ** 2), max(0, r[3] / g - M[j, i] ** 2)
TOP = {"llm_a_large_chat_1", "llm_a_large_chat_2", "llm_a_large_tools_1", "llm_a_large_tools_2", "llm_b_high_code", "llm_b_xhigh_code"}
kind = ["top" if k in TOP else t["kind"][k] for k in N]
for i, k in enumerate(kind):
    if k in ("top", "llm_b", "llm_a", "ours", "real"):
        M[i, i], Va[i, i] = 2350, 350**2
T3 = [ix["ours"], ix["real1"], ix["real3"]]
kinds = ["top", "llm_b", "llm_a", "watch", "stranger", "example", "share", "value", "random", "pace", "fixed"]
B = np.zeros((11, n))
for q, k in enumerate(kinds):
    m = [i for i in range(n) if kind[i] == k]
    B[q, m] = 1 / max(1, len(m))  # an empty kind adds nothing
tgt = np.array([3112, 3121, 3112, 2442, 2677.0])


def stats(w):
    pay = M @ w
    o = np.argsort(pay)
    return pay, (pay * w).sum(), pay[o][np.searchsorted(np.cumsum(w[o]), 0.5)]


def loss(s):
    w = s @ B * 0.98
    w[T3] += 0.02 / 3
    w /= w.sum()
    pay, avg, mid = stats(w)
    got = np.r_[pay[T3], avg, mid]
    simple = s[5:].sum()
    return (((got - tgt) / [25, 15, 15, 40, 40]) ** 2).sum() + ((simple - 0.235) / 0.05) ** 2, got


def fits(seeds=60, steps=1500):
    out = []
    for sd in range(seeds):
        rng = np.random.default_rng(sd)
        s = rng.dirichlet(np.ones(11))
        L = loss(s)
        for _ in range(steps):
            q = np.clip(s * np.exp(rng.normal(0, 0.35, 11) * (rng.random(11) < 0.35)), 1e-4, None)
            q /= q.sum()
            l = loss(q)
            if l[0] < L[0]:
                s, L = q, l
        out.append((L[0], s, L[1]))
    out.sort(key=lambda z: z[0])
    return out


if __name__ == "__main__":
    F = fits()
    print([round(f[0], 1) for f in F[::10]])
    G = [f for f in F if f[0] <= np.median([f[0] for f in F])]
    S = np.array([f[1] for f in G])
    print(len(G), "rooms; got", np.mean([f[2] for f in G], 0).round(0))
    print({k: (round(100 * np.median(S[:, i])), round(100 * S[:, i].min()), round(100 * S[:, i].max())) for i, k in enumerate(kinds)})
    # share weights carry over to the opponents by name
    r = saved("rows.json")
    gr = r["games"]
    names = [k for k in N if k not in ("ours", "real1", "real3")]
    W = np.array([[w[ix[k]] for k in names] for w in S @ B])
    W /= W.sum(1, keepdims=True)
    P = {}
    Q = {}
    co = {}
    for a, b, x in r["rows"]:
        P.setdefault(a[2:], {})[b] = x[0] / gr
        Q.setdefault(a[2:], {})[b] = (x[2] / gr - (x[0] / gr) ** 2) / gr
        co.setdefault(a[2:], {})[b] = x[5] / gr
    ours = np.array([P["ours"][k] for k in names])
    res = {}
    for v in P:
        a = np.array([P[v][k] for k in names])
        d = W @ (a - ours)
        se = np.sqrt((W**2) @ np.array([Q[v][k] + Q["ours"][k] for k in names])).mean()
        res[v] = (d.mean(), d.min(), d.max(), se)
        print(
            "%-30s pay %.0f  vs ours %+7.1f [%+.1f,%+.1f] se<=%.1f  coins left %.0f"
            % (v, (W @ a).mean(), d.mean(), d.min(), d.max(), se, (W @ np.array([co[v][k] for k in names])).mean())
        )
    kk = np.array([kind[ix[k]] for k in names])
    lab = {
        "top": "six strongest LLM rivals",
        "llm_b": "other LLM rivals",
        "llm_a": "other LLM rivals",
        "watch": "copy/snipe rules",
        "stranger": "unfamiliar rules",
        "random": "random bidders",
    }
    grp = np.array([lab.get(k, "simple rules") for k in kk])
    by = {}
    for q in dict.fromkeys(grp):
        m = grp == q
        o = [np.array([P[v][k] for k in names])[m].mean() for v in ("ours", "real1", "real3")]
        c = [(W[:, m] @ (np.array([P[v][k] for k in names]) - ours)[m]).mean() for v in ("real1", "real3")]
        by[q] = (*o, W[:, m].sum(1).mean(), *c)
        print("%-24s ours %.0f #1 %.0f #3 %.0f | room share %.2f | adds to #1-ours %+.1f, #3-ours %+.1f" % (q, *by[q]))
    # luck in the real format and replays of the round
    rng = np.random.default_rng(1)
    pl = {q: [] for q in T3}
    gap = []
    for s in S:
        w = s @ B
        for _ in range(300):
            c = rng.multinomial(240, w)
            e = np.r_[np.repeat(np.arange(n), c), T3]
            cnt = np.bincount(e, minlength=n)
            tot = (M @ cnt - M.diagonal()) / 242
            sd = np.sqrt((Va @ cnt) / 2) / 242
            y = tot[e] + sd[e] * rng.standard_normal(len(e))
            o = y[-3:]
            gap.append(o[1] - o[0])
            for q in range(3):
                pl[T3[q]].append((y > o[q]).sum() + 1)
    print("luck sd per bot", np.round(sd[T3], 1))
    print("places", {N[q]: (np.bincount(np.minimum(v, 6))[1:] / len(v)).round(2) for q, v in pl.items()})
    gap = np.array(gap)
    print("#1-ours replay gap mean %.1f sd %.1f; P(ours ahead) %.2f" % (gap.mean(), gap.std(), (gap < 0).mean()))
