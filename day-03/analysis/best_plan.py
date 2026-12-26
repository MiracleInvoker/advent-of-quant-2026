"""Search every set of cutoffs for the least exploitable opener (needs numba, a few seconds).

python3 best_plan.py bsksb sbksb
"""

import sys, time
import numpy as np
from numba import njit, prange
from solver import *

cs = np.concatenate([np.zeros((3, 3, 1, N), int), np.cumsum(T, axis=2)], 2).astype(np.int64)


@njit(parallel=True, cache=True)
def best(cs, acts):
    B = np.full((101, 3), -(10**9))
    A = np.zeros((101, 4), np.int64)
    for a in prange(0, 101):
        for b in range(a, 101):
            for c in range(b, 101):
                for d in range(c, 101):
                    s = 0
                    for j in range(101):
                        m = 10**9
                        for r in range(3):
                            v = (
                                cs[acts[0], r, a, j]
                                + cs[acts[1], r, b, j]
                                - cs[acts[1], r, a, j]
                                + cs[acts[2], r, c, j]
                                - cs[acts[2], r, b, j]
                                + cs[acts[3], r, d, j]
                                - cs[acts[3], r, c, j]
                                + cs[acts[4], r, 101, j]
                                - cs[acts[4], r, d, j]
                            )
                            if v < m:
                                m = v
                        s += m
                    if s > B[a, 0]:
                        B[a, 0] = s
                        A[a] = (a, b, c, d)
    k = B[:, 0].argmax()
    return B[k, 0], A[k]


for p in sys.argv[1:]:
    t = time.time()
    print(p, *best(cs, np.array([AM[x] for x in p])), "%.0fs" % (time.time() - t))
