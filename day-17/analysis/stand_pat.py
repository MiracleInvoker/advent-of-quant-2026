"""The question 51 answers: what if everyone repeats their first height?"""

from compare import *

A = np.tile(Fi[:, None], (1, 3)).astype(np.int64)
v = [tot(53, [6, 8, h], A) for h in range(1, 71)]
print(
    "--- everyone repeats their first height: best after-high",
    int(np.argmax(v)) + 1,
    "51:",
    round(v[50], 3),
    "14:",
    round(v[13], 3),
    "50..56",
    np.round(v[49:56], 3),
)
