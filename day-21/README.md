# Day 21, 21 Dec — Twenty-One Pips

Set by Nirav

The workshop has run out of dice, so every elf paints their own. Each elf gets **21** pips, the same as a normal die, to put on six blank faces however they like. Tonight every die meets every other die, and nothing is rolled.

**Your die.** Put all **21** pips on the six faces. A face can hold any whole number of pips: faces can repeat, be blank (0), or go above 6. A normal die is $1 + 2 + 3 + 4 + 5 + 6 = 21$. The order of the faces doesn't matter.

**A match.** Every face of your die meets every face of the other elf's die, which makes **36** face-offs. The face with more pips wins a face-off, and equal faces win for nobody. Whoever wins more face-offs wins the match. A level match is half a win for each of you.

### Example

Three elves paint these dice:

- A: 3, 3, 3, 3, 3, 6
- B: 2, 2, 2, 5, 5, 5
- C: 1, 4, 4, 4, 4, 4

A beats B **21** to 15. Each of A's five 3s beats B's three 2s, which is 15, and A's 6 beats all six of B's faces, which makes 21. B's three 5s beat A's five 3s, which is 15.

B beats C **21** to 15: B's three 5s beat all six of C's faces (18) and its three 2s beat C's 1 (3), while C's five 4s beat B's three 2s (15).

And C beats A **25** to 11: C's five 4s beat A's five 3s (25), while A's 3s beat C's 1 (5) and A's 6 beats all six of C's faces (6).

**Everyone against everyone.** At midnight your die plays every other elf's die once. Your win rate is the share of those matches you win, counting a level match as half.

"Elves" means everyone who submitted today. You can change your answer twice before midnight.

## Scoring

**Advent score.** You place by your win rate, and your place sets your points on the points curve.

**Points curve**

$P = 30 + 70 \cdot \dfrac{1 - u}{1 + 2u}$, where $u$ is the share ahead of you

| Rank    | Points  |
| ------- | ------- |
| 1st     | 100     |
| Top 10% | 82.5    |
| Top 20% | 70      |
| Top 30% | 60.625  |
| Top 40% | 53.3333 |
| Top 50% | 47.5    |
| Top 60% | 42.7273 |
| Top 70% | 38.75   |
| You     | 37.75   |
| Top 80% | 35.3846 |
| Top 90% | 32.5    |
| Last    | 30      |

---

| Win rate | Place        | Points |
| -------- | ------------ | ------ |
| 36.79%   | 229th of 319 | +37.8  |

664320 won 62, level 110, lost 146.

## Results

| Answers | Best  | Median | Different dice |
| ------- | ----- | ------ | -------------- |
| 319     | 76.4% | 52.8%  | 69             |

The best die to bring tonight was 773310 winning 76.3%. A normal die would have won 32.9%.

| Most painted | Elves | Win rate |
| ------------ | ----- | -------- |
| 766110       | 40    | 67.6%    |
| 766200       | 27    | 57.6%    |
| 666300       | 20    | 42.9%    |
| 765300       | 14    | 42.8%    |
| 655320       | 14    | 24.8%    |

| Best win rates | Elves | Win rate |
| -------------- | ----- | -------- |
| 773310         | 2     | 76.4%    |
| 774111         | 1     | 74.8%    |
| 773220         | 2     | 74.7%    |
| 764211         | 7     | 74.5%    |
| 764220         | 1     | 74.2%    |

| Highest face | Elves | Average win rate |
| ------------ | ----- | ---------------- |
| 6 or less    | 167   | 38.9%            |
| 7 to 9       | 152   | 62.2%            |
| 10 to 14     | 0     | —                |
| 15 or more   | 0     | —                |
