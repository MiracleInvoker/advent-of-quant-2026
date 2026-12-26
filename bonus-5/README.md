# Bonus round 5, 23 to 25 Dec — Santa's Wrapped Boxes

Strategy

Set by Madhav

Santa has 100 wrapped boxes left over, and two elves bidding for them. Inside the boxes are **1, 2, 3, ... up to 100** candy canes, one box of each, wrapped so they all look the same and brought out in a random order.

**Bidding.** Each elf has **2,525** gold coins to bid with, for the whole game, half as many as there are candy canes in all the boxes. Each round one box goes up, and both elves bid at the same time, a whole number of coins from 0 up to what they have left. The higher bid pays its bid to Santa and opens the box, keeping its candy canes. If the bids are equal, nobody pays and nobody gets the box: its candy canes are lost.

Coins are only for bidding: boxes hold candy canes, not coins, and coins left at the end are worth nothing. Your score is the candy canes in the boxes you open.

**The peek.** Whoever won the last box gets to look inside the next one before bidding. Nobody peeks in round 1, or after a tie.

**What you see.** After every round you see both bids, so you always know how many coins the other elf has left. You see what was inside every box you open, but never what was inside the other elf's boxes.

### Example

Round 1: nobody can peek. You bid 30 and the other elf bids 20, so you pay 30 and open the box: 64 candy canes. You have $2525 - 30 = 2495$ coins left, and they still have 2,525. Round 2: you peek and see 9 candy canes. You bid 0, they bid 25 and take it. Now they peek at box 3, and you don't.

**Your strategy.** Write `strategy(peek, coins, bids, opened)`:

- `peek` is the number of candy canes in this round's box if you won the last one, otherwise `0`.
- `coins` is how many coins you have left.
- `bids` is this game's rounds so far, oldest first, each a pair `[yours, theirs]`. A round you won is one where your bid was higher, so `for mine, theirs in bids:` walks through the game.
- `opened` is the candy canes in the boxes you opened, oldest first.

Return your bid. A simple strategy, spreading the coins evenly and saving them when the peek shows a small box:

```python
def strategy(peek, coins, bids, opened):
    share = coins // (100 - len(bids))
    if 0 < peek < 30:
        return 0
    return share
```

### Matches and scoring

**Each match.** You play every other elf. Each pair plays **2 games** of 100 boxes, each with its own random order, and both elves in a game face the same boxes in the same order.

**Scoring.** You're ranked by the total candy canes you open over all your games, and your place sets your points. Your payoff is shown as candy canes per game.

### Code details

- A bid above your coins counts as all the coins you have left.
- A float is truncated to an int, so 37.9 bids 37.
- Your function sees only the current game and can't remember anything between calls. Everything you need is in the arguments.
- Lists work with `len`, `sum`, `min`, `max`, `in` and slices like `bids[-3:]`, but not methods like `opened.count(5)`.
- A move that errors, takes more than 20 ms or returns a negative number or anything that isn't a number bids 0. If more than 5% of your moves fail, you score 0.

## Scoring

You place by your payoff, and your place sets your points on the same curve as the daily puzzles. Each round's score replaces your worst day if it's higher.

**Points curve**

$P = 30 + 70 \cdot \dfrac{1 - u}{1 + 2u}$, where $u$ is the share ahead of you

| Rank    | Points  |
| ------- | ------- |
| 1st     | 100     |
| You     | 99.14   |
| Top 10% | 82.5    |
| Top 20% | 70      |
| Top 30% | 60.625  |
| Top 40% | 53.3333 |
| Top 50% | 47.5    |
| Top 60% | 42.7273 |
| Top 70% | 38.75   |
| Top 80% | 35.3846 |
| Top 90% | 32.5    |
| Last    | 30      |

## What your function can use

**Your function**

`def strategy(peek, coins, bids, opened):` returning a number. Helper functions and constants like `K = 5` are fine.

**You can use**

- `if` / `elif` / `else`, `for`, `while`, `break`, `continue`
- Arithmetic, comparisons, `and` / `or` / `not`, `x if c else y`
- Lists and tuples inside a function, list comprehensions
- Comments and docstrings

**Builtins**

`abs` `all` `any` `bool` `enumerate` `float` `int` `len` `max` `min` `range` `round` `sorted` `sum` `zip`

**math**, always as `math.name`

`acos` `acosh` `asin` `asinh` `atan` `atan2` `atanh` `ceil` `comb` `copysign` `cos` `cosh` `degrees` `dist` `e` `erf` `erfc` `exp` `expm1` `fabs` `factorial` `floor` `fmod` `frexp` `fsum` `gamma` `gcd` `hypot` `inf` `isclose` `isfinite` `isinf` `isnan` `isqrt` `lcm` `ldexp` `lgamma` `log` `log10` `log1p` `log2` `modf` `nan` `nextafter` `perm` `pi` `pow` `prod` `radians` `remainder` `sin` `sinh` `sqrt` `tan` `tanh` `tau` `trunc` `ulp`

**Not allowed**

`import`, strings, `lambda`, `class`, `try`, `with`, `global`, `is`, dicts and sets, default arguments, and names starting with `_`. Top-level values must be constants.

**Limits**

50 ms per call and 8,000 characters. An error, timeout or invalid value counts as 0 for that input. Over 5% of inputs failing scores 0.

---

| Payoff    | Place      | Points |
| --------- | ---------- | ------ |
| 3112.2263 | 2nd of 243 | 99.1   |

Replaces your worst daily score if it's higher.

## Results

| Entries | Best payoff | Median payoff | Candy canes per game, average | Boxes taken (not tied) | Price per box, average    | The elf peeking took the box |
| ------- | ----------- | ------------- | ----------------------------- | ---------------------- | ------------------------- | ---------------------------- |
| 245     | 3121.3765   | 2676.8992     | 2,442.1                       | 97%                    | 47.9 coins for 50.5 canes | 61%                          |

## How elves bid

Every strategy also bid in the same test positions: the first box, a mid-game position with each possible peek, the same position against a harder bidder, and late with few coins left.

| Bid                                           | You | Best | Room |
| --------------------------------------------- | --- | ---- | ---- |
| Start of the game, 2,525 coins                |     |      |      |
| Round 1, no peek                              | 35  | 44   | 38.7 |
| Round 21, 2,175 coins left                    |     |      |      |
| Peek shows 5                                  | 5   | 1    | 6.8  |
| Peek shows 20                                 | 24  | 27   | 18.4 |
| Peek shows 35                                 | 30  | 33   | 31.4 |
| Peek shows 50                                 | 44  | 38   | 37.8 |
| Peek shows 65                                 | 46  | 47   | 42.1 |
| Peek shows 80                                 | 46  | 47   | 48.9 |
| Peek shows 95                                 | 46  | 47   | 52.6 |
| Peek shows 100                                | 46  | 47   | 53.4 |
| No peek                                       | 44  | 38   | 36.5 |
| No peek, against an elf who bid twice as hard | 46  | 55   | 39.1 |
| Round 86, 400 coins left                      |     |      |      |
| Peek shows 90                                 | 31  | 31   | 50.6 |
| No peek                                       | 31  | 31   | 40   |

| Style                                | Elves | Average   | Best      |
| ------------------------------------ | ----- | --------- | --------- |
| Never bids                           | 1     | 0         | 0         |
| Reacts to the other elf's bids (You) | 186   | 2604.3626 | 3121.3765 |
| Bids by the peeked value             | 52    | 1972.6943 | 2820.3354 |
| Ignores the peek                     | 4     | 1715.4568 | 2420.4815 |

## Top strategies

### 1st 3121.3765

```python
def carry(t, old, new):
    if t < 3:
        return t
    return max(0, (t - old[0] + 0.5) * new[1] / old[1] - 0.5 + new[0])

def pick(guess, rate, give, pi, cap):
    best = -1000000000.0
    for b in [1] + [int(g[0] + g[1] + 1) for g in guess]:
        b = min(b, cap)
        win = got = pay = 0
        for x, h, w, v in guess:
            p = w * min(1, max(0, (b - x - 0.5) / h / 2 + 0.5))
            win += p
            got += p * (v - rate * b)
            pay += (w - p) * x
        got += give * pay
        if got + pi * win > best + 1e-09:
            best = got + pi * win
            out = (b, win, got, pay)
    return out

def strategy(peek, coins, bids, opened):
    n = len(bids)
    left = 100 - n
    if n == 0:
        return 44
    avg = (5050 - sum(opened)) / (100 - len(opened))
    c = theirs = 2525
    hid = 0
    us = ema = mean = last = 25
    blind = []
    peeked = []
    for i in range(n + 1):
        now = ((0, theirs / (100 - i)), (0, (c + theirs) / (100 - i)), (0, 1), (us, 1), (ema, 1), (0, max(1, theirs // (100 - i))))
        if i == n:
            break
        us, t = bids[i]
        ema += 0.066 * (us - ema)
        if hid:
            peeked = [(t, now, (mean, last))] + peeked
            mean += 0.111 * (us - mean)
            last = us
        else:
            blind = [(t, now)] + blind
        c -= us * (us > t)
        hid = t > us
        theirs -= t * hid
    if left == 1 or theirs < 1:
        return max(1, theirs + 1)
    cap = min(coins, theirs + 1)
    value = peek or avg
    seen = (1 - 0.945 ** (len(blind) - 1)) / 0.055
    miss, k = min([(sum([0.945 ** i * abs(carry(blind[i + 1][0], blind[i + 1][1][j], blind[i][1][j]) - blind[i][0]) for i in range(len(blind) - 1)]) + 0.224 * seen * (j > 0), j) for j in (0, 2, 3, 4)])
    miss = miss / seen if seen else 2.458
    top = 1
    mine = [(1.263 * now[0][1], 3.102, 0.216, value)]
    for j in (0, 2, 1, 3, 5):
        lo = -1000000000.0
        hi = 1000000000.0
        fit = 0
        for t, old in blind[:16]:
            a, q = old[j]
            lo = max(lo, (t - a) / q)
            hi = min(hi, (t - a + 1) / q)
            if lo > hi - 1e-09:
                break
            fit += 1
            if fit > top:
                top = fit
                rule = (j, lo, hi)
    if top > 1:
        j, lo, hi = rule
        if top >= 5:
            miss = 0
            k = j % 5
        a, q = now[j]
        lo = max(0, int(a + lo * q + 1e-09))
        hi = min(theirs, max(lo, math.ceil(a + hi * q - 1e-09) - 1))
        mine += [(x, 0.5, 0.096 * top ** 2.694 / (hi - lo + 1), value) for x in range(lo, hi + 1)]
    blur = max(0.5, 1.201 + 0.522 * miss)
    w = 1
    for t, old in blind[:4]:
        mine += [(min(theirs, carry(t, old[k], now[k])), blur, w, value)]
        w *= 0.945
    price = sum([g[0] * g[2] for g in mine]) / sum([g[2] for g in mine])
    hit, f = max([(sum([0 < g[0] - g[2][i] < 8.805 for g in peeked]), i) for i in (0, 1)])
    raw = [(r * price, 1.742, 0.224) for r in (0, 0.997, 2.492, 3.738, 5.233)]
    w = 1
    for t, old, was in peeked[:10]:
        a = t - was[f]
        if hit > 0.235 * (len(peeked) + 2) and 0 < a < 8.805:
            raw += [((mean, last)[f] + a, 1.351, w)]
        else:
            raw += [(carry(t, old[k], now[k]), 1.742, w)]
        w *= 0.882
    total = sum([g[2] for g in raw])
    them = []
    a = 0
    for y, h, w in sorted(raw):
        them += [(min(theirs, y), h, w / total, avg * (2 * a + w) / total)]
        a += w
    lam = 3.781 * avg / now[1][1] / (1 + math.exp((coins / (coins + theirs) - 0.306) / 0.324))
    step = lam * 0.199
    cost = price + blur + 1
    pi = 0
    for i in range(6):
        c = coins
        d = theirs
        for s in range(4 if i < 5 else 1):
            q = ((d + k * c) / (1 - s / 4) / left / now[k][1]) ** (k < 2)
            r = lam * q
            u = (k < 2) * 0.351 * r * c / d
            p = min(1, max(0, 1 - (r * cost + u * price - pi) / 2 / avg))
            b, win, got, pay = pick(them, r, u, pi, cap)
            a = 1.01 - p + win
            pi = 0.421 * max(0, (p * (avg * (2 - p) - r * cost) + (1 - p) * u * price - got) / max(0.15, a))
            q *= left / 4 / a
            c -= q * ((win + 0.01) * p * cost + (1 - p) * win * b)
            d = max(1, d - q * (1 - p) * ((win + 0.01) * price + pay))
            if c < 0:
                break
        lam += step if c < 0 else -step
        step *= 0.642
    b = pick(them if hid else mine, r, u, pi, cap)[0]
    low = min([g[1] for g in bids]) > 8
    if seen > 1.5 and miss > (11.761 if low else 13.046):
        q = now[1][1] / 50.5
        if low:
            b = (15.865 + 0.528 * peek if peek else 55.229) * q
        elif peek:
            b += 0.83 * ((4.253 + 0.639 * peek) * q - b)
    return max(1, min(cap, int(b)))
```

### 2nd 3112.2263

```python
def mean(x):
    return sum(x) / len(x)

def table(atoms, coins, pad, mu, most):
    total = sum([w for x, w in atoms])
    pay = sum([x * w for x, w in atoms])
    out = [[0, 0, mu * pay / total]]
    win = 0
    for x, w in sorted(atoms):
        win += w
        pay -= x * w
        b = min(most, math.ceil(x - 0.02) + pad)
        if b <= coins:
            out = out + [[b, win / total, mu * pay / total]]
    return out

def score(rows, lam, value, slope):
    return [[f * (value + slope * f - lam * b) + p, b] for b, f, p in rows]

def looseness(marks):
    fit = size = 0
    for x, v in marks:
        if v:
            rank = 50.5 - 50.5 * mean([(y < x) + (y <= x) for y, z in marks])
            fit += rank * (v - 50.5 + rank)
            size += rank * rank
    return min(1, max(0, 2 * fit / (size + 1500) - 1))

def learner(past, s, m, see):
    rows = table([[x * m, 0.92 ** i] for i, x in enumerate(past[::-1][:16])] + [[x * m, 0.15] for x in [0.04, 1, 1.2, 1.5, 2]], 9999, 1.5, 14 / m, 9999)
    if see:
        return [max(score(rows, 14 / s, 18 + v, 0))[1] for v in range(5, 100, 10)]
    good = score(rows, 14 / s, 18, 50.5)
    return [b for u, b in good if u >= max(good)[0] - 1]

def refs(s, m, alls, mine):
    return [s, 1, m, alls[-1], mean(alls[-10:]), mean(mine[-8:]) * m]

def forecast(rows, now, prior):
    best = [1e+99]
    for j in range(6):
        xs = [[x if x < 6 else x * now[j] / r[j] if j < 3 else max(0, x - r[j] + now[j]), w] for x, r, k, w in rows]
        big = [z for z, r in zip(xs, rows) if r[0] > 5]
        tot = sum([w for x, w in big]) + 1e-06
        mid = sum([x * w for x, w in big]) / tot
        var = sum([w * (x - mid) ** 2 for x, w in big]) / tot + 0.035
        if j:
            var = var * 3.8 + 0.315 / (tot + 0.1)
        best = min(best, [var, j, xs])
    var, j, xs = best
    return (xs + [[x * now[0], 0.02] for x in prior], var, 1 + (var >= 0.64) + (var >= 1.85), j > 2)

def strategy(peek, coins, bids, opened):
    if not bids:
        return 35
    left = 100
    them = me = 2525
    last = won = 0
    dark, lit, marks = ([], [], [])
    alls, blind, seen = ([28], [1.1], [1.3])
    for a, b in bids:
        b = min(b, them)
        s, m = (max(0.5, them / left), max(0.5, me / left))
        mine = blind if last < 0 else seen
        row = [[b, refs(s, m, alls, mine), mine, 0.905 ** (len(bids) - 100 + left)]]
        if last < 0:
            lit = lit + row
            marks = marks + [[b / s, opened[won] if a > b else 0]]
        else:
            dark = dark + row
        if last > 0:
            seen = seen + [a / m]
        else:
            blind = blind + [a / m]
        alls = alls + [a]
        left -= 1
        last = (a > b) - (a < b)
        if last > 0:
            me -= a
            won += 1
        if last < 0:
            them -= b
    s, m = (them / left, coins / left)
    see = last < 0
    most = them + 1
    if left < 2 or coins < 1 or them < 1 or (m >= most):
        return min(coins, most)
    if m >= 0.6 * most:
        return 0 if 0 < peek <= 100 - 100 * m / most else most
    avg = (5050 - sum(opened) - peek) / max(1, 100 - len(opened) - (peek > 0))
    rho = max(0.05, m / s)
    mu = avg / 50.5 / s * min(1, 2 / rho)
    lam = mu * 17 * rho ** (-0.75)
    mu = mu * 11.5 * rho ** (-0.4)
    hid, low, pad, one = forecast(lit, refs(s, m, alls, blind), [0, 0.04, 0.5, 1.05, 1.25, 1.5, 1.9, 2.4])
    shown, wide, gap, two = forecast(dark, refs(s, m, alls, seen), [0.04, 0.9, 1, 1.1, 1.3, 1.6, 2, 2.4])
    loose = avg * looseness(marks)
    b = table(shown, coins, gap, mu, most)
    a = table(hid, coins, pad, mu, most)
    edge = 20
    for i in range(2):
        edge = 0.3 * edge + 0.7 * (mean([max(score(b, lam, edge + v * avg / 50.5, 0))[0] for v in [10, 30, 50, 70, 90]]) - max(score(a, lam, edge + loose, avg - loose))[0])
    know = min(len(dark), len(lit))
    edge = (know * edge + 35) / (know + 1.75)
    atoms, rows, mine = (hid, lit, blind) if see else (shown, dark, seen)
    if not see:
        low, pad = (wide, gap)
    tries = rows[-4:]
    if len(tries) > 2 and low > (0.2 if see else 0.05) * s * s:
        hits = mean([min([abs(y - x) for y in learner(past, r[0], r[2], see)]) < 2.5 for x, r, past, w in tries])
        guess = learner(mine, s, m, see)
        hits = 10 * hits * hits * sum([w for x, w in atoms]) / len(guess)
        atoms = atoms + [[x, hits] for x in guess]
    return max([[u - 0.2 * lam * (one + two) * x, x] for u, x in score(table(atoms, coins, pad, mu, most), lam, edge + (loose if see else peek or avg), see * (avg - loose))])[1]
```

### 3rd 3112.214

```python
def strategy(peek, coins, bids, opened):
    if len(bids) < 1:
        return min(33, coins)
    c = d = 2525
    n = 100
    s = z = u = up = dn = seen = 0
    e = f = own = 25
    x = mu = md = 1
    Y = [25] * 5
    Q = [25] * 5
    W = [25] * 5
    Z = []
    P = [[1] * i for i in (2, 3, 4, 5, 7)]
    for a, o in [i for i in bids[:99]] + [(0, -1)]:
        q = max(0, d / n)
        r = c / n
        if n <= 160 - len(bids):
            B = [max(0, i) + 0.1 for i in [q, int(q), int(r), (q + r) / 2, 24.9] + [q * i[0] for i in P] + [q * x * mu ** z * md ** u, own + z * up - u * dn]]
            B += [i + 1.47 for i in [e, f] + [sum(i) / len(i) for i in [g[-i:] for g in (Y, Q, W) for i in (1, 2, 3, 5, 10, 20, 99)]] + [Y[-i] for i in (2, 3, 4, 5)] + [max([(sum([j <= i for j in Q[-6:]]) * (g * q - i - 1), i) for i in Q[-6:]])[1] for g in (1.66, 2.38, 3.89)]]
            Z += [(s, o, B)]
        if o < 0:
            break
        seen += s
        if s < 1:
            g = x
            x = (o + 0.1) / (q + 0.1)
            if u:
                dn = (z * up + own - o) / u
                md = min(9, (x / g / mu ** z) ** (1 / u))
            elif z:
                up = o - own
                mu = x / g
            own = o
            z = u = 0
            Q += [a]
        P = [i[1:] + [i[0] if s else x] for i in P]
        Y += [a]
        e += (a - e) * 0.121
        f += (a - f) * 0.351
        n -= 1
        s = 0
        if o > a:
            s = 1
            u += 1
            d -= o
        elif a > o:
            z = 1
            c -= a
            W += [a]
    c = coins
    if n < 2 or d < 1 or c < 1:
        return max(0, min(c, d + 1))
    I = range(42)
    M = [1] * 42
    E = (0.167, 0.332, 0.244, 0.74, 0.31, 0.373, 0.476, 0.455, 0.527, 0.859, 0.828, 0.663, 0.22, 0.489, 0.266, 0.819, 0.349, 0.719, 1.18, 0.41, 0.264, 0.559, 0.699, 0.679, 0.627, 0.589, 0.492, 0.577, 0.507, 0.579, 0.54, 0.544, 0.539, 0.552, 0.786, 0.749, 0.701, 0.664, 0.276, 0.405, 0.353, 0.576)
    for j in range(s + 1):
        G = [0] * 42
        m = 0
        for t, o, b in Z[:-1]:
            if t == j:
                X = [abs(o - M[i] * b[i]) for i in I]
                E = [E[i] * 0.91 + 0.09 * X[i] / (X[i] + 7.04) for i in I]
                G = [G[i] * 0.961 + (X[i] < 1.03) for i in I]
                M = [o / i for i in b]
                m += 1
        h, k = min([(E[i], i) for i in I])
        x = min(d, max(1, M[k] * B[k]))
        if j < 1:
            p = x
            H = h
            F = k
    if H > 0.44 and n < 82.6 and (sum(opened) < 29.1 * (104 - n)):
        return min(c, d + 1, int((c + d) / n * (0.224 + 0.0119 * peek if peek else ([0, 0.4, 0.77, 1.09, 0.12, 0.59, 0.95, 1.26] * 13)[seen])))
    S = [(M[i] * B[i], 0.43 * ((h + 0.109) / (E[i] + 0.109)) ** 6.27) for i in I] + ([(p * i, 0.196) for i in (0.41, 0.868, 0.675, 1.56)] if s else [(p * i, 0.0676 * (h + 0.321)) for i in (0, 0.6, 0.9, 1, 1.1, 1.3, 1.6, 2.2)] + [(Q[-i] + 0.754, 0.344 * h * 0.961 ** i) for i in range(1, min(13, len(Q) - 4))])
    w = 1
    g = -1
    for i in range(2, len(Z) + 1):
        t, o, b = Z[-i]
        if t == s:
            w *= 1 if s else 0.817
            r = o / b[k] * B[k]
            S += [(r, w)]
            if s < 1:
                if g > -1:
                    S += [(max(0, p + g - r), w * 0.357)]
                g = r
    w, j = max([(G[i], -i) for i in I])
    w = min(0.97, 0.0123 * w / (1.036 - 0.961 ** m))
    S += [(M[-j] * B[-j], sum([i for x, i in S]) * w / (1 - w))]
    z = 55.3 * (n - 1) / (c + d) ** 2
    L, U, v = ((0.583, 0.68, 15), (0.757, 0.174, 12.8), (0.611, 0, 3.59))[(F > 3) + (F > 4)]
    r = p * 0.69 if F < 4 else p
    L *= z * d + (0.376 - 0.399 * H) * max(2.09, 127 - 104 * c / n / (min(r, 1.2 * q) + 1)) / (r + 1.75)
    U *= z * c
    W = sum([w for x, w in S]) * 0.00408
    S = [(min(d, x), w) for x, w in S if w > W]
    W = sum([w for x, w in S])
    A = (-9999, 0)
    D = []
    for b in [0] + [int(x) + i for x, w in S for i in (0, 1, 2)]:
        if b <= c and (b in D) < 1:
            D += [b]
            a = sum([w * min(1, b - x) for x, w in S if x < b]) / W
            A = max(A, (a * ((peek or 50.5) * (1 - 0.193 * s * (1 - a)) + 0.305 * v - L * b) + sum([w * min(1, x - b) * (U * x - 0.517 * v) for x, w in S if x > b]) / W - (0.0849 + 0.344 * (F > 4)) * L * b, -b))
    return -A[1]
```

## Your submission

```python
def mean(x):
    return sum(x) / len(x)


def table(atoms, coins, pad, mu, most):
    # For each bid that just beats one of their likely bids: [bid, chance to win, worth of what they pay when I lose]
    total = sum([w for x, w in atoms])
    pay = sum([x * w for x, w in atoms])
    out = [[0, 0, mu * pay / total]]
    win = 0
    for x, w in sorted(atoms):
        win += w
        pay -= x * w
        b = min(most, math.ceil(x - 0.02) + pad)
        if b <= coins:
            out = out + [[b, win / total, mu * pay / total]]
    return out


def score(rows, lam, value, slope):
    # [worth, bid] for each bid. When they peek, a higher bid of theirs means a better box: that is the slope
    return [[f * (value + slope * f - lam * b) + p, b] for b, f, p in rows]


def looseness(marks):
    # Compares the boxes I opened with their peeking bids: 0 when higher bids mean better boxes, up to 1 when they clearly do not
    fit = size = 0
    for x, v in marks:
        if v:
            rank = 50.5 - 50.5 * mean([(y < x) + (y <= x) for y, z in marks])
            fit += rank * (v - 50.5 + rank)
            size += rank * rank
    return min(1, max(0, 2 * fit / (size + 1500) - 1))


def learner(past, s, m, see):
    # The bids of an elf that learns from my past bids (per coin of my share) and plays its best reply
    rows = table([[x * m, 0.92 ** i] for i, x in enumerate(past[::-1][:16])] + [[x * m, 0.15] for x in [0.04, 1, 1.2, 1.5, 2]], 9999, 1.5, 14 / m, 9999)
    if see:
        return [max(score(rows, 14 / s, 18 + v, 0))[1] for v in range(5, 100, 10)]
    good = score(rows, 14 / s, 18, 50.5)
    return [b for u, b in good if u >= max(good)[0] - 1]


def refs(s, m, alls, mine):
    # What their bid may follow: their share, nothing, my share, my last bids, my bids in the situation that matters to them
    return [s, 1, m, alls[-1], mean(alls[-10:]), mean(mine[-8:]) * m]


def forecast(rows, now, prior):
    # Use the reference that makes their past bids look steadiest. Returns likely bids [bid, weight], the spread, a safety margin and the reference
    best = [1e99]
    for j in range(6):
        xs = [[x if x < 6 else x * now[j] / r[j] if j < 3 else max(0, x - r[j] + now[j]), w] for x, r, k, w in rows]
        big = [z for z, r in zip(xs, rows) if r[0] > 5]
        tot = sum([w for x, w in big]) + 0.000001
        mid = sum([x * w for x, w in big]) / tot
        var = sum([w * (x - mid) ** 2 for x, w in big]) / tot + 0.035
        if j:
            var = var * 3.8 + 0.315 / (tot + 0.1)
        best = min(best, [var, j, xs])
    var, j, xs = best
    return xs + [[x * now[0], 0.02] for x in prior], var, 1 + (var >= 0.64) + (var >= 1.85), j > 2


def strategy(peek, coins, bids, opened):
    if not bids:
        return 35
    left = 100
    them = me = 2525
    last = won = 0
    dark, lit, marks = [], [], []
    alls, blind, seen = [28], [1.1], [1.3]
    # Replay the game. Each row: their bid, what it may follow, the bids of mine they had seen, weight
    for a, b in bids:
        b = min(b, them)
        s, m = max(0.5, them / left), max(0.5, me / left)
        mine = blind if last < 0 else seen
        row = [[b, refs(s, m, alls, mine), mine, 0.905 ** (len(bids) - 100 + left)]]
        if last < 0:
            lit = lit + row
            marks = marks + [[b / s, opened[won] if a > b else 0]]
        else:
            dark = dark + row
        if last > 0:
            seen = seen + [a / m]
        else:
            blind = blind + [a / m]
        alls = alls + [a]
        left -= 1
        last = (a > b) - (a < b)
        if last > 0:
            me -= a
            won += 1
        if last < 0:
            them -= b
    s, m = them / left, coins / left
    see = last < 0
    most = them + 1
    if left < 2 or coins < 1 or them < 1 or m >= most:
        return min(coins, most)
    if m >= 0.6 * most:
        # Nearly enough coins to outbid their whole purse every time: do that, and skip only the smallest boxes
        return 0 if 0 < peek <= 100 - 100 * m / most else most

    # Prices: canes one of my coins could still win, what one of theirs costs me, what the next peek is worth.
    # Coins are worth more when good boxes are still out there, and less once I am far richer
    avg = (5050 - sum(opened) - peek) / max(1, 100 - len(opened) - (peek > 0))
    rho = max(0.05, m / s)
    mu = avg / 50.5 / s * min(1, 2 / rho)
    lam = mu * 17 * rho ** -0.75
    mu = mu * 11.5 * rho ** -0.4
    hid, low, pad, one = forecast(lit, refs(s, m, alls, blind), [0, 0.04, 0.5, 1.05, 1.25, 1.5, 1.9, 2.4])
    shown, wide, gap, two = forecast(dark, refs(s, m, alls, seen), [0.04, 0.9, 1, 1.1, 1.3, 1.6, 2, 2.4])
    loose = avg * looseness(marks)
    b = table(shown, coins, gap, mu, most)
    a = table(hid, coins, pad, mu, most)
    edge = 20
    for i in range(2):
        edge = 0.3 * edge + 0.7 * (mean([max(score(b, lam, edge + v * avg / 50.5, 0))[0] for v in [10, 30, 50, 70, 90]]) - max(score(a, lam, edge + loose, avg - loose))[0])
    know = min(len(dark), len(lit))
    edge = (know * edge + 35) / (know + 1.75)

    # Does a learning elf explain their last few bids? Then trust its next move
    atoms, rows, mine = (hid, lit, blind) if see else (shown, dark, seen)
    if not see:
        low, pad = wide, gap
    tries = rows[-4:]
    if len(tries) > 2 and low > (0.2 if see else 0.05) * s * s:
        hits = mean([min([abs(y - x) for y in learner(past, r[0], r[2], see)]) < 2.5 for x, r, past, w in tries])
        guess = learner(mine, s, m, see)
        hits = 10 * hits * hits * sum([w for x, w in atoms]) / len(guess)
        atoms = atoms + [[x, hits] for x in guess]

    # If their bids follow mine, every coin I bid makes later boxes dearer, win or lose
    return max([[u - 0.2 * lam * (one + two) * x, x] for u, x in score(table(atoms, coins, pad, mu, most), lam, edge + (loose if see else peek or avg), see * (avg - loose))])[1]
```
