"""Unpack the submitted network."""

import re, json, ast, numpy as np
from pathlib import Path

HERE = Path(__file__).resolve().parent

t = open(HERE.parent / "README.md").read()
src = re.findall(r"```python\n(.*?)```", t, re.S)[-1]
pairs = ast.literal_eval(re.search(r"pairs = (\[.*?\n    \])", src, re.S).group(1))
P = np.array(pairs)
W = np.hstack([P // 2445 - 1093, P % 2445 - 1093])  # 76x16
if __name__ == "__main__":
    print(
        "chars",
        len(src),
        "nodes",
        sum(1 for _ in ast.walk(ast.parse(src))),
        "weights",
        W.size,
        "range",
        W.min(),
        W.max(),
        "pairs block chars",
        len(re.search(r"pairs = (\[.*?\n    \])", src, re.S).group(1)),
    )
    plain = str(W.tolist()).replace(" ", "")
    print(
        "unpacked literal chars",
        len(plain),
        "packed min chars",
        len(str(P.tolist()).replace(" ", "")),
        "nodes unpacked: +",
        W.size - P.size,
        "unpacked neg count (extra UnaryOp nodes)",
        (W < 0).sum(),
    )
    print("max digits a", (P // 2445).max(), "b", (P % 2445).max())
    print("distribution |w|", np.percentile(np.abs(W), [50, 90, 99, 100]))
    import math

    ns = {"math": math}
    exec(src, ns)
    S = ns["strategy"]
    D = json.load(open(HERE.parent / "data.json"))
    for r, h, u in D["samples"]:
        print(r, h[:13], "->", S(r, h, u))
    typical = D["samples"][3][1]
    print("u matters after round 1?", {S(2, typical, u / 50) for u in range(50)})
