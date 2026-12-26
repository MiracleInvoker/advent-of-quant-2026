"""The modelled room for bonus round 5: every kind of bot we expect, as source code.

Three sources:
  bots/*.py    LLM rivals, untouched. Not in this repository: without them the pool is the hand-written rules only
  short rules  written here from templates, because every earlier bonus round had plenty of them
  random play  equilibrium-style bids drawn from a hash, since the function gets no random number
"""

from pathlib import Path

HERE = Path(__file__).resolve().parent

HEAD = """def strategy(peek, coins, bids, opened):
    left = 100 - len(bids)
    share = coins / left
    opp = 2525 - sum([t for m, t in bids if t > m])
    oshare = opp / left
"""
CAP = """    if opp <= 0:
        return 1
    if left == 1:
        return min(coins, opp + 1)
"""


def rule(blind, peeked, skip=0, safe=True, low="0", extra=""):
    """A short bot: skip small peeked boxes, one formula with the peek, one without."""
    return (
        HEAD
        + (CAP if safe else "")
        + extra
        + (f"    if 0 < peek < {skip}:\n        return {low}\n" if skip else "")
        + f"    if peek > 0:\n        bid = {peeked}\n    else:\n        bid = {blind}\n"
        + ("    return max(0, min(int(bid), coins, opp + 1))\n" if safe else "    return max(0, int(bid))\n")
    )


LAST = """    theirs = [t for m, t in bids]
    blind_t = [bids[i][1] for i in range(1, len(bids)) if bids[i - 1][0] > bids[i - 1][1]]
    peek_t = [bids[i][1] for i in range(1, len(bids)) if bids[i - 1][1] > bids[i - 1][0]]
    avg = sum(theirs[-10:]) / len(theirs[-10:]) if theirs else 25
    guess = sum(blind_t[-6:]) / len(blind_t[-6:]) if blind_t else oshare
    top = max(blind_t[-5:]) if blind_t else oshare
    seen = sum(peek_t[-8:]) / len(peek_t[-8:]) if peek_t else oshare
    last = theirs[-1] if theirs else 25
"""
HASH = """    h = coins * 7919 + len(bids) * 104729 + peek * 1299709 + sum(opened) * 15485863 + {salt}
    h = (h * 1103515245 + 12345) % 2147483648
    h = (h * 1103515245 + 12345) % 2147483648
    u = h / 2147483648
"""


def shorts():
    """name -> (family, source)"""
    out = {}

    def add(family, name, code):
        out[name] = (family, code)

    # the page's example and tiny edits of it
    example = "def strategy(peek, coins, bids, opened):\n    share = coins // (100 - len(bids))\n    if 0 < peek < {t}:\n        return 0\n    return share{plus}\n"
    for t in (30, 15, 20, 25, 35, 40, 50):
        add("example", f"ex{t}", example.format(t=t, plus=""))
    for t, plus in ((30, " + 1"), (30, " + 2"), (25, " + 5"), (40, " + 3")):
        add("example", f"ex{t}{plus.replace(' ', '')}", example.format(t=t, plus=plus))
    add("example", "even", example.format(t=1, plus=""))
    # own share times something, different with and without the peek
    for kb, kp, t in (
        (0.5, 1.5, 30),
        (0.7, 1.3, 30),
        (0.8, 1.2, 25),
        (0.9, 1.5, 40),
        (1.0, 1.5, 35),
        (1.0, 2.0, 50),
        (1.2, 1.2, 30),
        (1.5, 1.0, 30),
        (1.5, 1.5, 25),
        (0.6, 1.0, 20),
        (1.1, 1.3, 20),
        (2.0, 1.5, 40),
    ):
        add("share", f"sh{kb}/{kp}/{t}", rule(f"{kb} * share", f"{kp} * share", t))
    # proportional to the peeked value
    for kb, a, t in ((1.0, 1.0, 0), (0.8, 1.0, 10), (0.5, 1.2, 0), (1.0, 1.3, 20), (1.3, 1.0, 0), (0.7, 1.5, 15), (1.5, 1.3, 10), (1.2, 0.8, 0)):
        add("value", f"val{kb}/{a}/{t}", rule(f"{kb} * share", f"{a} * share * peek / 50.5", t))
    for kb, a in (("25", 0.5), ("20", 0.6), ("30", 0.8), ("share", 0.5), ("0.8 * share", 0.7), ("share", 1.0), ("10", 0.5), ("1", 0.6)):
        add("value", f"raw{kb.replace(' * ', '').replace('share', 's')}/{a}", rule(kb, f"{a} * peek", 0))
    add("value", "square", rule("share", "2 * share * (peek / 100) ** 2 * 1.5", 0))
    add("value", "tiers", rule("0.9 * share", "2.2 * share if peek > 80 else 1.6 * share if peek > 60 else share if peek > 35 else 0", 0))
    add("value", "tiers2", rule("1.2 * share", "2 * share if peek > 75 else 1.3 * share if peek > 45 else 0.4 * share", 15))
    # watching the other elf's coins or bids
    for kb, kp, t in ((1.0, 1.0, 30), (0.8, 1.0, 25), (1.0, 1.1, 40), (0.5, 1.0, 20)):
        add("watch", f"opp{kb}/{kp}/{t}", rule(f"{kb} * oshare + 1", f"{kp} * oshare + 1", t))
    for name, b, p, t in (
        ("copy+1", "last + 1", "last + 1", 30),
        ("avg+1", "avg + 1", "avg + 1", 30),
        ("snipe", "0.8 * share", "guess + 1 if peek > guess else 0", 0),
        ("snipe2", "share", "guess + 2 if peek > 0.8 * guess else 0", 15),
        ("snipetop", "1.2 * share", "top + 1 if peek + 10 > top else 0", 0),
        ("both", "min(seen + 1, 1.5 * share)", "guess + 1", 25),
        ("both2", "min(seen + 2, 45)", "min(top + 1, peek)", 20),
        ("low+snipe", "2", "guess + 1 if peek > 20 else 1", 0),
        ("half+snipe", "0.5 * share", "min(guess + 3, peek)", 20),
    ):
        add("watch", name, rule(b, p, t, extra=LAST))
    # one number, or pacing by time
    for k in (0, 1, 10, 25, 26, 30, 40, 50):
        add("fixed", f"always{k}", f"def strategy(peek, coins, bids, opened):\n    return {k}\n")
    add("fixed", "fix26/30", rule("26", "26", 30, safe=False))
    add("fixed", "fix35/50", rule("30", "45", 45, safe=False))
    add("pace", "late", rule("0.6 * share if left > 50 else 1.1 * share", "share if left > 50 else 1.5 * share", 30))
    add("pace", "early", rule("1.6 * share if left > 50 else share", "1.6 * share", 25))
    add("pace", "hoard", rule("5 if left > 60 else 1.2 * share", "10 if left > 60 else 1.5 * share", 30))
    # equilibrium-style: uniform bids without the peek, a line in the value with it
    for lo, hi, salt in ((0, 50, 1), (0, 76, 2), (14, 69, 3), (17, 67, 4), (19, 66, 5), (10, 40, 6), (17, 67, 77)):
        add(
            "random",
            f"eq{lo}-{hi}" + ("b" if salt == 77 else ""),
            rule(f"({lo} + {hi - lo} * u) * share / 25.25", f"({lo} + {hi - lo} * peek / 100) * share / 25.25", 0, extra=HASH.format(salt=salt)),
        )
    for w, t, salt in ((0.15, 30, 7), (0.3, 30, 8), (0.5, 20, 9)):
        add(
            "random",
            f"jit{w}",
            rule(f"share * {1 - w} + share * {2 * w} * u", f"share * {1 - w} + share * {2 * w} * u", t, extra=HASH.format(salt=salt)),
        )
    add("random", "wild", rule("60 * u", "60 * u", 20, extra=HASH.format(salt=10)))
    return out


def llm():
    out = {}
    for p in sorted((HERE / "bots").glob("*.py")):
        out[p.stem] = ("llm_a" if p.stem.startswith("llm_a") else "llm_b", p.read_text())
    return out


def strangers():
    """Bots kept out of all tuning: other habits people might bring, to test the final answer on."""
    out = {}
    last = "    lost = bids[-1][1] > bids[-1][0] if bids else False\n"
    climb = "    x = 22\n    for m, t in bids:\n        x = x + {up} if t > m else x - {down} if m > t else x + 1\n        x = max(1, min(80, x))\n"
    rules = {
        "front60": ("60 if left > 60 else share", "60 if left > 60 else share", 20, ""),
        "big100": ("100", "100", 0, ""),
        "half+10": ("30", "peek // 2 + 10", 0, ""),
        "parity": ("2 * share if len(bids) % 2 else 1", "1.6 * share", 30, ""),
        "climb2/1": ("x", "x", 30, climb.format(up=2, down=1)),
        "climb3/3": ("x", "x * peek / 45", 0, climb.format(up=3, down=3)),
        "median+1": (
            "sorted(theirs[-5:])[len(theirs[-5:]) // 2] + 1 if theirs else 26",
            "sorted(theirs[-5:])[len(theirs[-5:]) // 2] + 1 if theirs else 26",
            35,
            LAST,
        ),
        "max3cap": ("min(max(theirs[-3:]) + 1, 1.5 * share) if theirs else 30", "min(max(theirs[-3:]) + 1, 1.8 * share) if theirs else 30", 25, LAST),
        "min(v,avg+2)": ("0.9 * share", "min(peek, avg + 2)", 0, LAST),
        "peekbudget": ("0.5 * share", "1.8 * share * peek / 50", 25, ""),
        "sleeper": ("0.3 * share if left > 30 else 2 * share", "0.5 * share if left > 30 else 2.5 * share", 20, ""),
        "three": ("share * (0 if u < 0.25 else 1 if u < 0.6 else 2)", "share * (1 if u < 0.5 else 2)", 25, HASH.format(salt=21)),
        "jackpot": ("0.9 * share", "4 * share if peek > 89 else share", 25, ""),
        "tophalf": ("0.8 * share", "2 * share", 50, ""),
        "mirror": ("last", "last", 20, LAST),
        "between": ("(share + oshare) / 2 + 1", "(share + oshare) / 2 + 1", 28, ""),
        "noise10": ("share - 10 + 20 * u", "share - 10 + 20 * u", 30, HASH.format(salt=22)),
        "purse": ("25", "peek * coins / (coins + opp) + 5", 0, ""),
        "snipe-low": ("0.6 * share", "guess + 1 if peek > guess else 0", 0, LAST),
        "snipe-rand": ("(12 + 55 * u) * share / 25.25", "guess * 1.15 + 1 if peek > 30 else 1", 0, LAST + HASH.format(salt=23)),
        "weights": ("coins / (left + 1)", "1.1 * coins * peek / (5050 - sum(opened))", 0, ""),
        "stepdown": ("1.4 * share if lost else 0.8 * share", "1.2 * share", 30, last),
        "cube": ("1.1 * share", "3.5 * share * (peek / 100) ** 3 + 1", 0, ""),
        "logistic": ("share", "2.2 * share / (1 + 2.718 ** ((50 - peek) / 12))", 0, ""),
    }
    for name, (blind, peeked, skip, extra) in rules.items():
        out[name] = ("stranger", rule(blind, peeked, skip, extra=extra))
    return out


def pool():
    return {**llm(), **shorts()}


if __name__ == "__main__":
    import engine

    everyone = pool()
    fams = {}
    for name, (family, code) in {**everyone, **strangers()}.items():
        f = engine.load(code)
        bad = max(engine.play(f, engine.load(everyone[o][1]), engine.deck(1))[5] for o in ("sh1.0/1.5/35", "eq17-67", "always40"))
        assert bad == 0 or family in ("llm_a", "llm_b"), (name, bad)  # LLM rivals stay as they came, mistakes included
        if bad:
            print(name, "fails up to", bad, "of 100 moves in one game")
        fams[family] = fams.get(family, 0) + 1
    print(sum(fams.values()), "bots", fams)
