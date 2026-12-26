# Day 4, 4 Dec — Snowball duel

Set by Sastikaa

Two elves walk toward each other over 100 steps. A snowball thrown at step $n$ hits with probability $n\%$: at step 1 it almost never hits, and at step 100 it always does.

- Each elf has exactly **one** snowball. The first elf to land a hit wins.
- The duel is **silent**: if your opponent throws and misses, you don't know it happened, so you throw at your planned step.
- If both elves throw at the same step, both throws count. Both hit or both miss is a draw.

Submit a whole number from **1 to 100**: the step at which you throw.

At midnight your step faces every other elf's step. No snowballs are actually thrown: Santa works out each elf's exact chance of winning and of losing. Your match score is your chance of winning minus your chance of losing, so it runs from $-1$ to $+1$, and your opponent gets the negative of it. If you throw first, at step $a$, against a later step $b$:

$$
\text{score} = \frac{a}{100} - \left(1 - \frac{a}{100}\right)\frac{b}{100}
$$

For example, 54 against 70 scores $0.54 - 0.46 \times 0.70 = +0.218$ for the player at 54.

Answer between 1 and 100.

## Scoring

**Your Advent score for today:** your place on $S$, the sum of your match scores, among all $n$ players:

$$
100 \times \frac{\text{players you beat} + \tfrac12 \times \text{players you tie}}{n - 1}
$$

Rescored this way on 16 Dec. It was first scored as $50 + 50 \cdot \frac{S}{n - 1}$, which kept almost everyone between 22 and 52.

Day 4 was scored this way, before the points curve. From day 13, your place sets your points.

---

| Your step | Place        | Points |
| --------- | ------------ | ------ |
| 44        | 203rd of 522 | +57.58 |

Ahead in 271, level in 38, behind in 212 of your duels. Average +0.016 a duel.

## Results

| Answers | Best score | Best step  |
| ------- | ---------- | ---------- |
| 522     | 99.81      | 63 (99.81) |

|     | Points on each step against this room | People on each step |           |
| --- | ------------------------------------- | ------------------- | --------- |
| 1   | 0.10                                  | 2                   |           |
| 2   | 0.38                                  | 0                   |           |
| 3   | 0.38                                  | 0                   |           |
| 4   | 0.38                                  | 0                   |           |
| 5   | 0.38                                  | 0                   |           |
| 6   | 0.38                                  | 0                   |           |
| 7   | 0.38                                  | 0                   |           |
| 8   | 0.38                                  | 0                   |           |
| 9   | 0.48                                  | 2                   |           |
| 10  | 0.77                                  | 1                   |           |
| 11  | 0.96                                  | 0                   |           |
| 12  | 0.96                                  | 0                   |           |
| 13  | 0.96                                  | 0                   |           |
| 14  | 0.96                                  | 0                   |           |
| 15  | 0.96                                  | 0                   |           |
| 16  | 0.96                                  | 0                   |           |
| 17  | 0.96                                  | 0                   |           |
| 18  | 0.96                                  | 0                   |           |
| 19  | 0.96                                  | 0                   |           |
| 20  | 0.96                                  | 1                   |           |
| 21  | 1.15                                  | 0                   |           |
| 22  | 1.15                                  | 0                   |           |
| 23  | 1.15                                  | 0                   |           |
| 24  | 1.15                                  | 0                   |           |
| 25  | 1.15                                  | 1                   |           |
| 26  | 1.34                                  | 0                   |           |
| 27  | 1.34                                  | 0                   |           |
| 28  | 1.34                                  | 0                   |           |
| 29  | 1.34                                  | 1                   |           |
| 30  | 4.22                                  | 1                   |           |
| 31  | 4.41                                  | 1                   |           |
| 32  | 5.57                                  | 1                   |           |
| 33  | 7.77                                  | 4                   |           |
| 34  | 9.60                                  | 7                   |           |
| 35  | 11.90                                 | 1                   |           |
| 36  | 18.62                                 | 5                   |           |
| 37  | 24.38                                 | 3                   |           |
| 38  | 52.30                                 | 2                   |           |
| 39  | 68.81                                 | 12                  |           |
| 40  | 92.32                                 | 17                  |           |
| 41  | 97.22                                 | 24                  |           |
| 42  | 86.08                                 | 28                  |           |
| 43  | 73.90                                 | 25                  |           |
| 44  | 57.58                                 | 39                  | You       |
| 45  | 37.81                                 | 17                  |           |
| 46  | 40.50                                 | 11                  |           |
| 47  | 49.81                                 | 12                  |           |
| 48  | 45.49                                 | 21                  |           |
| 49  | 30.33                                 | 23                  |           |
| 50  | 25.62                                 | 8                   |           |
| 51  | 33.11                                 | 6                   |           |
| 52  | 42.03                                 | 5                   |           |
| 53  | 61.52                                 | 2                   |           |
| 54  | 66.03                                 | 7                   |           |
| 55  | 70.73                                 | 8                   |           |
| 56  | 80.04                                 | 5                   |           |
| 57  | 89.73                                 | 10                  |           |
| 58  | 94.43                                 | 5                   |           |
| 59  | 78.12                                 | 15                  |           |
| 60  | 64.59                                 | 8                   |           |
| 61  | 67.18                                 | 5                   |           |
| 62  | 76.49                                 | 2                   |           |
| 63  | 99.81                                 | 3                   | Best step |
| 64  | 81.96                                 | 15                  |           |
| 65  | 62.76                                 | 11                  |           |
| 66  | 51.54                                 | 6                   |           |
| 67  | 34.93                                 | 13                  |           |
| 68  | 26.68                                 | 3                   |           |
| 69  | 23.32                                 | 8                   |           |
| 70  | 20.73                                 | 5                   |           |
| 71  | 15.36                                 | 17                  |           |
| 72  | 11.71                                 | 1                   |           |
| 73  | 12.38                                 | 4                   |           |
| 74  | 12.86                                 | 1                   |           |
| 75  | 13.34                                 | 4                   |           |
| 76  | 13.82                                 | 0                   |           |
| 77  | 19.19                                 | 0                   |           |
| 78  | 20.15                                 | 1                   |           |
| 79  | 22.26                                 | 3                   |           |
| 80  | 24.76                                 | 1                   |           |
| 81  | 33.78                                 | 0                   |           |
| 82  | 47.60                                 | 1                   |           |
| 83  | 52.69                                 | 2                   |           |
| 84  | 48.18                                 | 5                   |           |
| 85  | 48.75                                 | 0                   |           |
| 86  | 53.65                                 | 2                   |           |
| 87  | 53.17                                 | 3                   |           |
| 88  | 42.99                                 | 5                   |           |
| 89  | 27.54                                 | 6                   |           |
| 90  | 19.87                                 | 2                   |           |
| 91  | 21.88                                 | 1                   |           |
| 92  | 21.50                                 | 3                   |           |
| 93  | 19.39                                 | 3                   |           |
| 94  | 17.56                                 | 6                   |           |
| 95  | 10.94                                 | 7                   |           |
| 96  | 8.54                                  | 4                   |           |
| 97  | 7.01                                  | 4                   |           |
| 98  | 6.14                                  | 5                   |           |
| 99  | 4.99                                  | 5                   |           |
| 100 | 2.78                                  | 14                  |           |

Step 63 would have scored 99.81 against this room, 42.23 more than yours.

### Most common answers

|     |     |
| --- | --- |
| 44  | 39  |
| 42  | 28  |
| 43  | 25  |
| 41  | 24  |
| 49  | 23  |

## Explanation

**Throwing early** gives your opponent a free shot if you miss. **Waiting** risks being hit first. Against one fixed opponent at step $b$, the best reply is to throw one step earlier, at $b - 1$, as long as $b$ is above about 42. Below that, it pays to hold your snowball all the way to 100: anyone throwing that early misses more often than not, and then you can't miss.

So no single step is right: whatever the room does, some other step beats it. That's why the chart above shows the best step against the room that actually played.

**The theory.** This is a silent duel, studied by Blackwell and Karlin in the 1940s-50s. The equilibrium is a mix: never throw before about step 34, and spread the rest of your throws so that later steps are rarer, with weight falling like $1/\text{step}^3$. In the continuous version, with hit chance $t$, the density is $\tfrac{1}{4t^3}$ on $[\tfrac13, 1]$. A whole room playing that mix would all score about 50.

Steps 1 to 17 are each beaten by some other step whatever everyone else does.
