# Bonus round 3, 17 to 19 Dec — The Gift Tag Bluff

Strategy

Set by Madhav

Two elves each draw a gift tag from Santa's sack, a whole number from 1 to 100 that only they can see. Santa will pay the **larger of the two tags** in candy canes,

$$
X = \max(x_1, x_2),
$$

and the elves haggle over who gets that prize, raising each other until one of them calls.

**Bidding.** The elves take turns. The first one must open with a bid of at least **1**. Each bid after that must be higher than the last, and the highest possible bid is **100**. On your turn you either raise or call.

**Calling.** If you call, you sell the prize to the other elf at their last bid $B$: they pay you $B$ and Santa pays them $X$. So they make $X - B$ and you make $B - X$, and the game ends. Facing a bid of 100, you must call.

_Example._ Your tag is 30 and theirs is 70, so $X = 70$. You open at 20, they raise to 45, you raise to 60, they raise to 75, and you call. They bought the prize at 75 and it's worth 70, so they lose 5 candy canes and you win 5.

**Your strategy.** Write `strategy(x, bids)`. `x` is your tag and `bids` is this game's bids so far, oldest first, so the last one is the bid you face. It's empty when you open. Return a higher bid to raise, or `0` to call.

You don't need the whole history. A simple strategy that looks only at your tag and the bid you face works fine:

```python
def strategy(x, bids):
    bid = bids[-1] if bids else 0
    if bid < x:
        return bid + 1
    return 0
```

### Matches and scoring

**Each match.** You play every other elf. Each pair plays **10 deals**, and each deal is played twice with the tags swapped, so the luck of the draw evens out. You open one game of each deal.

**Scoring.** You're ranked by your total candy canes over all your games, and your place sets your points. Your payoff is shown as candy canes per game.

### Code details

- `bids` takes turns between the two of you.
- To raise, return a whole number higher than the last bid, up to 100. Anything not higher than the last bid calls.
- When you open, anything below 1 opens at 1.
- A float is truncated to an int, so 37.9 bids 37.
- Your function sees only the current game and can't remember anything between calls.
- Lists work with `len`, `sum`, `min`, `max`, `in` and slices like `bids[-2:]`, but not methods like `bids.count(5)`.
- A move that errors, takes more than 20 ms or returns anything outside 0 to 100 counts as a call (or, when you open, a bid of 1). If more than 5% of your moves fail, you score 0.

## Scoring

You place by your payoff, and your place sets your points on the same curve as the daily puzzles. Each round's score replaces your worst day if it's higher.

**Points curve**

$P = 30 + 70 \cdot \dfrac{1 - u}{1 + 2u}$, where $u$ is the share ahead of you

| Rank    | Points  |
| ------- | ------- |
| 1st     | 100     |
| Top 10% | 82.5    |
| You     | 80.75   |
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

`def strategy(x, bids):` returning a number from 0 to 100. Helper functions and constants like `K = 5` are fine.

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
| 3.2431 | 35th of 304 | 80.8   |

Replaces your worst daily score if it's higher.

## Results

| Entries | Best payoff | Median payoff |
| ------- | ----------- | ------------- |
| 304     | 3.6295      | 2.3205        |

## How elves played

Every strategy also opened a game at five tags against a scripted elf that always raises by 1. Each row is the highest bid it made before calling. Fair value is what the prize is worth on average to an elf with that tag, before any bids.

| Your tag         | You | Best | Room | Fair value |
| ---------------- | --- | ---- | ---- | ---------- |
| 10               | 63  | 59   | 49.1 | 51         |
| 30               | 63  | 67   | 58.4 | 54.9       |
| 50               | 79  | 77   | 69.4 | 62.8       |
| 70               | 89  | 85   | 80.3 | 74.7       |
| 90               | 97  | 95   | 92.3 | 90.6       |
| Opens at, tag 50 | 1   | 1    | 4.1  | -          |
| Average raise    | 1   | 1    | 1.3  | -          |

| Style                          | Elves | Average | Best    |
| ------------------------------ | ----- | ------- | ------- |
| Ignores its tag                | 14    | -4.1594 | 1.0931  |
| Stops below its tag            | 4     | -19.092 | -9.9658 |
| Stops at its tag               | 38    | -9.265  | -4.6206 |
| Between its tag and fair value | 16    | -4.1534 | 0.2518  |
| Stops near fair value          | 98    | 2.4193  | 3.6256  |
| Goes past fair value (You)     | 134   | 2.3584  | 3.6295  |

## Top strategies

### 1st 3.6295

```python
def strategy(x, bids):
    bid = bids[-1] if bids else 0
    limit = int(55 + 0.45 * x)
    if bid < limit:
        return bid + 1
    return 0
```

### 2nd 3.6256

```python
def strategy(x, bids):
    if not bids:
        return 1
    bid = bids[-1]
    if bid >= 100:
        return 0
    prev_bid = bids[-2] if len(bids) >= 2 else 0
    jump = bid - prev_bid
    if jump >= 15:
        limit = (100 + 2 * x) // 3
    else:
        limit = (4300 + 57 * x) // 100
    if bid < limit:
        return bid + 1
    return 0
```

### 3rd 3.6144

```python
def strategy(x, bids):
    bid = bids[-1] if bids else 0
    stop = max(50, (x + 100) // 2)
    if bid < min(stop, 99):
        return bid + 1
    return 0
```

## Your submission

```python
def strategy(x, bids):
    if not bids:
        return 1
    b = bids[-1]
    if b >= 100:
        return 0
    if b == 99:
        return 100 if x == 100 else 0
    if x == 100:
        return b + 1
    if x == 99:
        return b + 1 if b < 99 else 0

    jumped = (len(bids) == 1 and b >= 5) or (len(bids) >= 2 and b - bids[-2] >= 5)
    if jumped and b >= 80 and x < 85:
        return 0

    if x <= 44:
        t = 64
    elif x <= 55:
        t = 79
    elif x <= 70:
        t = 89
    elif x <= 88:
        t = 95
    else:
        t = 97

    if b < t:
        return b + 1
    return 0
```
