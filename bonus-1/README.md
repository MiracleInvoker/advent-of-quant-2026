# Bonus round 1, 13 to 14 Dec — The maximum game

Strategy

Set by IITM Quant Guild

You're put in a room with **9 other players**. Each of you privately gets a signal $x$, a whole number from 1 to 100, uniform and independent. The prize is worth the **highest signal in the room**,

$$
V = \max(x_1, \ldots, x_{10}),
$$

but you only see your own.

Everyone bids at once. The **highest bid wins** the prize and **pays its own bid**, for a profit of $V - b$. Everyone else gets 0. A tie for the highest bid goes to one of them at random.

Then the rooms are reshuffled and it's played again, **2,000,000 times** each. You're ranked by your average profit per auction, and your place sets your points.

Write `strategy(x)` that returns your bid (an int), from 0 to 100. A float is truncated to an int, so 37.9 bids 37.

## Scoring

You place by your payoff, and your place sets your points on the same curve as the daily puzzles. Each round's score replaces your worst day if it's higher.

**Points curve**

$P = 30 + 70 \cdot \dfrac{1 - u}{1 + 2u}$, where $u$ is the share ahead of you

| Rank    | Points  |
| ------- | ------- |
| 1st     | 100     |
| You     | 99.47   |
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

`def strategy(x):` returning a number from 0 to 100. Helper functions and constants like `K = 5` are fine.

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

| Payoff | Place      | Points |
| ------ | ---------- | ------ |
| 0.5028 | 2nd of 397 | 99.5   |

Replaces your worst daily score if it's higher.

## Results

| Entries | Best payoff | Median payoff |
| ------- | ----------- | ------------- |
| 397     | 0.5048      | 0.2627        |

## Bids

| Signal  | 10   | 25   | 50   | 75   | 90   | 100  |
| ------- | ---- | ---- | ---- | ---- | ---- | ---- |
| You     | 73   | 73   | 73   | 80   | 90   | 91   |
| Best    | 68   | 68   | 68   | 74   | 90   | 92   |
| Average | 43.9 | 50.2 | 60.9 | 73.7 | 83.8 | 90.2 |

For signals 50 to 100 the room bid 101% of its signal on average, the winner 106%, you 111%.

| Bid for signals 50-100 | Elves | Average | Best   |
| ---------------------- | ----- | ------- | ------ |
| Above the signal       | 185   | 0.2304  | 0.5048 |
| At the signal          | 5     | 0.261   | 0.3783 |
| 95-99%                 | 30    | 0.3635  | 0.4981 |
| 90-95%                 | 57    | 0.3517  | 0.493  |
| 80-90%                 | 110   | 0.2442  | 0.4241 |
| 60-80%                 | 5     | 0.051   | 0.1669 |
| Under 60%              | 5     | 0.1885  | 0.4733 |

## Top strategies

### 1st 0.5048

```python
def strategy(x):
    if x <= 62:
        return 68
    if x <= 71:
        return 69
    if x <= 74:
        return 73
    if x <= 76:
        return 74
    if x <= 78:
        return 82
    if x <= 82:
        return 83
    if x == 83:
        return 86
    if x <= 86:
        return 87
    if x <= 89:
        return 88
    if x == 90:
        return 90
    if x <= 97:
        return 91
    return 92
```

### 2nd 0.5028

```python
def strategy(x):
    if x <= 62:
        return 73
    if x <= 67:
        return 74
    if x <= 71:
        return 76
    if x <= 74:
        return 78
    if x <= 75:
        return 80
    if x <= 76:
        return 82
    if x <= 80:
        return 83
    if x <= 83:
        return 86
    if x <= 84:
        return 87
    if x <= 86:
        return 88
    if x <= 88:
        return 89
    if x <= 92:
        return 90
    return 91
```

### 3rd 0.5001

```python
def strategy(x):
    if x < 86:
        return max(76.0, x + 1.0)
    if x < 91:
        return 90.15
    return 91.05
```

## Your submission

```python
def strategy(x):
    if x <= 62:
        return 73
    if x <= 67:
        return 74
    if x <= 71:
        return 76
    if x <= 74:
        return 78
    if x <= 75:
        return 80
    if x <= 76:
        return 82
    if x <= 80:
        return 83
    if x <= 83:
        return 86
    if x <= 84:
        return 87
    if x <= 86:
        return 88
    if x <= 88:
        return 89
    if x <= 92:
        return 90
    return 91
```
