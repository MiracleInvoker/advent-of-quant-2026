"""Where the gap to the top three came from, by kind of opponent."""

from replay import *


def j2(a):
    name, q = a
    w, s = tmpl()[q]
    f = load(C[name])
    g = load(s)
    rng = random.Random(q)
    return name, q, sum(match(f, g, rng)[0] for _ in range(200)) / 200


if __name__ == "__main__":
    R = tmpl()
    kinds = ["always throw", "always keep"]
    names = [
        "TFT",
        "contrite TFT",
        "firm TFT",
        "TF2T",
        "2 of last 4",
        "25% budget",
        "3 in a row",
        "TF2T + budget",
        "grudge 3",
        "grim",
        "grudge 6",
        "probe then alternate",
        "throws every 10th",
        "Pavlov",
        "throws every 7th",
        "suspicious TFT",
    ]
    for e in range(5):
        kinds += names
    N = ["mine", "#1", "#2", "#3"]
    with Pool(15) as p:
        O = {(n, q): v for n, q, v in p.imap_unordered(j2, [(n, q) for n in N for q in range(len(R))], chunksize=4)}
    W = sum(w for w, _ in R)
    G = {}
    for q, (w, s) in enumerate(R):
        g = G.setdefault(kinds[q], [0] * 5)
        g[4] += w
        for i, n in enumerate(N):
            g[i] += w * O[n, q]
    print("%-22s %5s" % ("opponent", "n"), *["%7s" % n for n in N], "  share of gap to mean of top3")
    for k, g in G.items():
        print("%-22s %5.0f" % (k, g[4]), *["%7.3f" % (g[i] / g[4]) for i in range(4)], "   %+.4f" % ((sum(g[1:4]) / 3 - g[0]) / W))
