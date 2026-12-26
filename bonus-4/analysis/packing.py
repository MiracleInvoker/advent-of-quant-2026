"""Characters and syntax nodes of four ways to store the same weights."""

import ast, re
from net import *

n = lambda s: sum(1 for _ in ast.walk(ast.parse(s)))
blk = re.search(r"    pairs = \[.*?\n    \]\n    w = .*?\n", src, re.S).group(0)


def ver(lst, line):
    return src.replace(blk, "    " + line % str(lst).replace(" ", "") + "\n")


c = lambda s: len(s)
A = ver(W.tolist(), "w = %s")
B = ver((W + 1093).tolist(), "w = [[x-1093 for x in r] for r in %s]")
C = ver(P.tolist(), "w = [[x//2445 - 1093 for x in r] + [x%%2445 - 1093 for x in r] for r in %s]")
for k, s in (("submitted", src), ("plain signed weights", A), ("offset only", B), ("packed, no whitespace", C)):
    print("%-24s %5d chars %5d nodes" % (k, len(s), n(s)))
