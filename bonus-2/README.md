# Bonus round 2, 15 to 16 Dec — The Snowball Truce

Strategy

Set by Madhav

Every evening the elves pair off on the meadow behind the workshop with an armful of snowballs. Each round, two elves choose at the same time: **keep the truce** or **throw**. A throw at an elf keeping the truce is the best feeling on the meadow, but two elves who throw every round both end up soaked.

**Each round.** The candy canes you win:

|               | They keep | They throw |
| ------------- | --------- | ---------- |
| **You keep**  | 3         | 0          |
| **You throw** | 5         | 1          |

**Each match.** You play one match against every other elf. Every match is **50** rounds.

**Cold fingers.** Snowballs slip. Each round, each elf's move is flipped by mistake **5%** of the time: a keep becomes a throw, or a throw a keep. Both of you see the moves as they actually happened, flips included.

**Your strategy.** Write `strategy(mine, theirs)`. `mine` and `theirs` are this match's moves so far, oldest first, as lists of `1` (keep) and `0` (throw). Both are empty in round 1 and always the same length, so this is round `len(mine) + 1`. Return `1` to keep the truce or `0` to throw; anything from 0 to 1 is rounded, so 0.7 keeps. Your function sees only the current match and can't remember anything between calls. Lists work with `len`, `sum`, `min`, `max`, `in` and slices like `theirs[-3:]`, but not methods like `theirs.count(0)`.

_Example._ Tit-for-tat keeps the truce first, then copies the other elf's last move:

```python
def strategy(mine, theirs):
    if len(theirs) == 0:
        return 1
    return theirs[-1]
```

**Scoring.** You're ranked by your total candy canes over all your matches, and your place sets your points. Your payoff is shown as candy canes per round. A move that errors, takes more than 20 ms or returns anything else counts as a throw, and if more than 5% of your moves fail, you score 0.

## Scoring

You place by your payoff, and your place sets your points on the same curve as the daily puzzles. Each round's score replaces your worst day if it's higher.

**Points curve**

$P = 30 + 70 \cdot \dfrac{1 - u}{1 + 2u}$, where $u$ is the share ahead of you

| Rank    | Points  |
| ------- | ------- |
| 1st     | 100     |
| Top 10% | 82.5    |
| You     | 71.60   |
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

`def strategy(mine, theirs):` returning a number from 0 to 1. Helper functions and constants like `K = 5` are fine.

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

| Payoff | Place       | Points |
| ------ | ----------- | ------ |
| 2.726  | 62nd of 330 | 71.6   |

Replaces your worst daily score if it's higher.

## Results

| Entries | Best payoff | Median payoff |
| ------- | ----------- | ------------- |
| 330     | 2.8161      | 2.6305        |

## How elves played

Every strategy also played three scripted elves with no slips: one that always keeps, one that always throws, and one that keeps but throws once, in round 10.

| Trait                   | You               | Best          | Room |
| ----------------------- | ----------------- | ------------- | ---- |
| Opens with keep         | Yes               | Yes           | 93%  |
| Never throws first      | Yes               | Yes           | 77%  |
| Hits back               | No                | Yes           | 39%  |
| Forgives                | Yes               | Yes           | 77%  |
| Keeps against a thrower | 0%                | 0%            | 6%   |
| Throws at the end       | From round 49     | From round 48 | 69%  |
| Style                   | Lets one throw go | Tit for tat   | -    |

| Style             | Elves | Average | Best   |
| ----------------- | ----- | ------- | ------ |
| Always throw      | 14    | 1.5192  | 1.7345 |
| Throws first      | 62    | 2.4475  | 2.8092 |
| Grudger           | 10    | 2.4686  | 2.8001 |
| Tit for tat       | 74    | 2.7324  | 2.8161 |
| Lets one throw go | 166   | 2.6142  | 2.7688 |
| Always keep       | 4     | 2.4063  | 2.4691 |

229 elves kept the truce but threw at the end, from round 49 on average, and averaged 2.6538 candy canes a round. The 25 who kept it to the last round averaged 2.5099.

## Top strategies

### 1st 2.8161

```python
def strategy(mine, theirs):
    n = len(mine)
    md = 0
    td = 0
    unp = 0
    lastpun = -5
    hostile = 0
    forg = 0
    retal = 0
    lastthr = -10
    pav = 0
    tftev = 0
    mk = 0
    code = 1
    for i in range(n + 1):
        code = 1
        if i == 0:
            code = 1
        elif i >= 47:
            code = 10
        elif hostile == 1:
            code = 11
        elif unp >= 4 and 5 * unp > i:
            code = 11
        elif pav >= 2 and pav > 2 * tftev:
            if mine[i - 1] == theirs[i - 1]:
                code = 2
            else:
                code = 13
        elif td == 1:
            code = 14
        elif md == 1:
            code = 3
        elif i >= 6 and i <= 44 and (retal == 0) and (forg >= 1):
            k = 4 - forg
            if k < 2:
                k = 2
            if sum(mine[i - k:i]) == k and sum(theirs[i - k:i]) == k and (4 * mk >= 3 * (i + 1)):
                code = 15
        if i < n:
            a = mine[i]
            b = theirs[i]
            if lastthr == i - 1:
                if b == 1:
                    forg = forg + 1
                else:
                    retal = retal + 1
            if a == 0 and td == 0 and (md == 0) and (code == 1 or code == 15):
                lastthr = i
            if i >= 1 and mine[i - 1] == 1 and (theirs[i - 1] == 0):
                if b == 0:
                    pav = pav + 1
                else:
                    tftev = tftev + 1
            if a == 1 and b == 1:
                md = 0
                td = 0
            elif a == 0 and b == 1:
                if td == 1:
                    td = 0
                    lastpun = i
                else:
                    md = 1
            elif a == 1 and b == 0:
                if md == 1:
                    md = 0
                elif lastpun != i - 1:
                    unp = unp + 1
                    td = 1
            else:
                md = 0
                td = 0
            mk = mk + a
            if i == 1 and theirs[0] == 0 and (theirs[1] == 0):
                hostile = 1
    if code < 10:
        return 1
    return 0
```

### 2nd 2.8092

```python
def strategy(mine, theirs):
    n = len(mine)
    if n == 0:
        return 1
    if n >= 47:
        return 0
    kept = sum(theirs)
    if n >= 5 and kept < 0.27 * n and (sum(theirs[-4:]) < 3):
        return 0
    tests = 0
    hits = 0
    for i in range(n - 1):
        if mine[i] == 0 and theirs[i] == 1:
            tests += 1
            if theirs[i + 1] == 0:
                hits += 1
    r = (hits + 0.5) / (tests + 1)
    if kept >= 0.807 * n:
        if tests >= 9 and hits == 0:
            return 0
        if tests == 0 and n >= 38 and (theirs[-1] == 1):
            return 0
        if n >= 12 and r < 0.67 and (theirs[-1] == 1) and (0 not in mine[-5:]):
            return 0
        if n >= 8 and 0.44 < r < 0.84 and (mine[-2:] == [0, 1]) and (theirs[-2:] == [1, 0]):
            return 0
    if theirs[-1] == 1:
        return 1
    if sum(theirs[-11:]) < 0.11 * min(n, 11):
        return 0
    if n >= 2 and mine[-2] == 0:
        return 1
    if n >= 3 and mine[-3] == 0:
        return 1
    if n >= 3 and mine[-1] == 0 and (1 in theirs[-5:]):
        return 1
    return 0
```

### 3rd 2.8077

```python
def strategy(mine, theirs):
    n = len(mine)
    if n >= 47:
        return 0
    if n == 0:
        return 1
    my_throws = n - sum(mine)
    their_throws = n - sum(theirs)
    if n >= 2 and 5 * their_throws >= 4 * n:
        return 0
    if n >= 10 and 3 * their_throws >= 2 * n:
        return 0
    if theirs[-1] == 0:
        if n >= 3 and sum(theirs[-3:]) == 0:
            return 0
        return 1 if 0 in mine[-3:] else 0
    if n >= 5 and sum(theirs[-5:]) <= 1:
        return 0
    if n < 6 or (my_throws == 0 and n < 30) or (my_throws == 1 and n < 8):
        return 1
    if 0 in mine[-5:]:
        return 1
    replies = 0
    for i in range(1, n):
        if mine[i - 1] == 0 and theirs[i] == 0:
            replies += 1
    return 1 if 5 * replies > my_throws else 0
```

## Your submission

```python
def strategy(mine, theirs):
    n = len(mine)
    if n >= 48:
        return 0
    if n == 0:
        return 1

    # Exact sequential binomial rejection bounds for p=0.05 (alpha < 0.001)
    thresh = (
        1, 2, 3, 3, 3, 4, 4, 4, 4, 4,
        5, 5, 5, 5, 5, 5, 5, 6, 6, 6,
        6, 6, 6, 6, 6, 7, 7, 7, 7, 7,
        7, 7, 7, 8, 8, 8, 8, 8, 8, 8,
        8, 8, 8, 9, 9, 9, 9, 9, 9, 9, 9
    )

    sm = 1
    st = 1
    just_retaliated = False
    two_tft_absorb = False
    two_tft_tries = 0

    c_sent = 0
    c_ignored = 0
    recent_c_sent = 0
    recent_c_ignored = 0
    unprov_opp = 0
    unprov_d = 0

    unprov_mine_d = 0
    unprov_mine_d_forgiven = 0
    consec_unprov_d_forgiven = 0
    prev_was_unprov_mine_d = False
    prev2_was_unprov_mine_d = False

    trans = 0
    last_forgive = -10

    for idx in range(n):
        m = mine[idx]
        t = theirs[idx]

        if idx >= 1:
            if t != theirs[idx - 1]:
                trans += 1
            if mine[idx - 1] == 1:
                c_sent += 1
                if t == 0:
                    c_ignored += 1
                if idx >= n - 12:
                    recent_c_sent += 1
                    if t == 0:
                        recent_c_ignored += 1
                if theirs[idx - 1] == 1:
                    unprov_opp += 1
                    if t == 0:
                        unprov_d += 1
            if prev_was_unprov_mine_d:
                unprov_mine_d += 1
                if t == 1:
                    unprov_mine_d_forgiven += 1
                    if prev2_was_unprov_mine_d:
                        consec_unprov_d_forgiven += 1

        prev2_was_unprov_mine_d = prev_was_unprov_mine_d
        prev_was_unprov_mine_d = (
            m == 0 and sm == 1 and st == 1
            and not just_retaliated and not two_tft_absorb
        )

        if two_tft_absorb and m == 1 and t == 0:
            sm = 1
            st = 1
            two_tft_absorb = False
            continue
        two_tft_absorb = False

        if just_retaliated and m == 1 and t == 0:
            sm = 1
            st = 1
            just_retaliated = False
            if two_tft_tries < 2:
                two_tft_absorb = True
                two_tft_tries += 1
            continue

        intended = 1 if (st == 1 or sm == 0) else 0
        just_retaliated = (intended == 0 and m == 0 and st == 0 and sm == 1 and t == 1)
        new_m = 1 if (m == 1 or (st == 0 and sm == 1)) else 0

        if (
            t == 0 and sm == 1 and st == 1 and m == 1
            and idx >= 4 and idx - last_forgive >= 7
            and unprov_d <= 1 + idx // 16
            and (idx < 1 or theirs[idx - 1] == 1)
        ):
            new_t = 1
            last_forgive = idx
        else:
            new_t = 1 if (t == 1 or (sm == 0 and st == 1)) else 0

        sm = new_m
        st = new_t

    # Lock into Throw against AllD, triggered Grim, Alternator, Pavlov, Random, or ZD bullies
    if n >= 7 and sum(theirs[-7:]) == 0 and (c_ignored >= 1 or n >= 10) and sum(mine[-8:-1]) >= 1:
        return 0
    if n >= 8 and sum(theirs[-8:]) <= 1 and c_ignored >= 2 and recent_c_ignored >= 2:
        return 0
    if n >= 10 and sum(theirs) <= 1 and c_ignored >= 1:
        return 0
    if recent_c_sent >= 4 and recent_c_ignored >= 3 and sum(theirs[-10:]) <= 3:
        return 0
    if unprov_opp >= 6 and unprov_d >= thresh[unprov_opp]:
        return 0
    if c_sent >= 10 and c_ignored * 10 >= c_sent * 3 and sum(theirs[-10:]) <= 7 and trans >= 12 and c_ignored >= 5:
        return 0

    # Passive exploitation of strictly unconditional/forgiving bots (AllC, TF2T, SoftMaj, SlowTFT)
    if sum(theirs[-6:]) >= 5:
        if unprov_mine_d == unprov_mine_d_forgiven and (unprov_mine_d_forgiven >= 3 or (n >= 30 and unprov_mine_d_forgiven >= 2)):
            if consec_unprov_d_forgiven >= 1:
                return 0
            return 0 if mine[-1] == 1 else 1

    return 1 if (st == 1 or sm == 0) else 0
```
