# Day 19, 19 Dec — The Late Arrivals

Set by Soumya

The elves are swapping gifts tonight, three at a time, and whoever holds the most valuable gift at the end wins. The catch is the sack: the elves who come early pick it over, and the ones who come late are too tired to steal much.

**Your turn.** The three elves go one by one. On your turn you either open a new gift from the sack, or steal a gift another elf is holding. If you steal from someone, they open a new gift straight away. They can't steal it back.

**Arriving late.** You choose when to arrive: any whole number from **1 to 100**. Elves take turns in order of arrival, so arriving later lets you see more gifts before you move. But the sack gets picked over. Arrive at $a$ and every gift you open is worth a whole number from 1 to $101 - a$, all equally likely:

| You arrive at | Gifts you can open |
| ------------- | ------------------ |
| 1             | worth 1 to 100     |
| 2             | worth 1 to 99      |
| 41            | worth 1 to 60      |
| 100           | worth only 1       |

If two elves arrive at the same time, their order is random.

**Tired elves.** You can't steal a gift worth more than the best gift your sack could give you. If your sack goes up to 60, you can steal a 50 but not an 80.

**When to steal.** Santa plays your turn for you. You steal the best gift you're allowed to take, as long as it's worth more than the average gift in your sack. Otherwise you open one. A sack of 1 to 60 averages 30.5, so you'd steal a 40 but not a 25. If two gifts tie for the best, you take one of them at random.

**Winning.** The most valuable gift wins. If gifts tie at the top, the win is shared.

### Example

Ann arrives at 10, Ben at 40 and you at 70. Ann goes first: her sack goes up to 91, and she opens an 80. Ben's sack only goes up to 61, so he can't steal the 80, and he opens a 50. Your sack only goes up to 31, so you can't steal either gift, and you open a 20. Ann wins.

Had you arrived at 45 instead, your sack would go up to 56 and average 28.5. You couldn't steal the 80, but you'd steal Ben's 50, and Ben would open a new gift from his sack. Ann's 80 still wins, since nothing left in Ben's sack can beat it.

**Everyone against everyone.** At midnight you play a contest with every possible pair of other elves, and Santa plays each contest many, many times. Your win rate is your average share of the win across all of them.

Answer between 1 and 100.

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
| You     | 47.42   |
| Top 60% | 42.7273 |
| Top 70% | 38.75   |
| Top 80% | 35.3846 |
| Top 90% | 32.5    |
| Last    | 30      |

---

| Win rate | Place        | Points |
| -------- | ------------ | ------ |
| 34.09%   | 154th of 324 | +47.4  |

You arrived at 11, with a sack of gifts worth 1 to 90. You won about 17,728.8 of your 52,003 contests. Ahead of 152, level with 18, behind 153.

## Results

| Answers | Elves | Best   | Median |
| ------- | ----- | ------ | ------ |
| 324     | 324   | 42.31% | 34.09% |

The median elf arrived at 12. Against tonight's room, the best arrival was 19, winning 42.27% of contests.

Above, the win rate for each arrival against tonight's room, yours in purple, the best in green. Below, how many elves arrived at each (square-root scale).

| Arrival | Elves | Win rate |      |
| ------- | ----- | -------- | ---- |
| 1       | 8     | 24.7336% |      |
| 2       | 5     | 24.5113% |      |
| 3       | 11    | 24.4945% |      |
| 4       | 20    | 25.6960% |      |
| 5       | 13    | 27.1514% |      |
| 6       | 17    | 28.4228% |      |
| 7       | 13    | 29.7713% |      |
| 8       | 12    | 30.6823% |      |
| 9       | 16    | 31.9446% |      |
| 10      | 8     | 32.8293% |      |
| 11      | 19    | 34.0785% | You  |
| 12      | 22    | 36.9474% |      |
| 13      | 14    | 39.4264% |      |
| 14      | 10    | 40.5842% |      |
| 15      | 2     | 40.3225% |      |
| 16      | 17    | 40.9006% |      |
| 17      | 7     | 42.1149% |      |
| 18      | 8     | 42.2539% |      |
| 19      | 6     | 42.2652% | Best |
| 20      | 3     | 41.6787% |      |
| 21      | 10    | 41.5627% |      |
| 22      | 1     | 41.2385% |      |
| 23      | 3     | 40.0338% |      |
| 24      | 3     | 39.1086% |      |
| 25      | 4     | 38.2751% |      |
| 26      | 10    | 38.3042% |      |
| 27      | 4     | 38.3112% |      |
| 28      | 3     | 37.5519% |      |
| 29      | 1     | 36.4089% |      |
| 30      | 4     | 35.4421% |      |
| 31      | 11    | 35.5543% |      |
| 32      | 3     | 35.6414% |      |
| 33      | 3     | 34.7749% |      |
| 34      | 4     | 34.1078% |      |
| 35      | 3     | 33.3797% |      |
| 36      | 2     | 32.5355% |      |
| 37      | 5     | 31.8322% |      |
| 38      | 2     | 31.2438% |      |
| 39      | 0     | 30.0596% |      |
| 40      | 2     | 29.0011% |      |
| 41      | 0     | 27.8667% |      |
| 42      | 1     | 26.7690% |      |
| 43      | 1     | 25.6854% |      |
| 44      | 2     | 24.8318% |      |
| 45      | 1     | 23.8878% |      |
| 46      | 0     | 22.9105% |      |
| 47      | 1     | 21.8384% |      |
| 48      | 1     | 21.0034% |      |
| 49      | 0     | 19.9867% |      |
| 50      | 1     | 19.1253% |      |
| 51      | 1     | 18.2383% |      |
| 52      | 0     | 17.4346% |      |
| 53      | 0     | 16.4493% |      |
| 54      | 0     | 15.6299% |      |
| 55      | 0     | 14.7018% |      |
| 56      | 0     | 13.9404% |      |
| 57      | 2     | 13.1951% |      |
| 58      | 1     | 12.6788% |      |
| 59      | 1     | 11.9799% |      |
| 60      | 0     | 11.3884% |      |
| 61      | 0     | 10.6198% |      |
| 62      | 0     | 10.0228% |      |
| 63      | 0     | 9.3082%  |      |
| 64      | 0     | 8.7641%  |      |
| 65      | 0     | 8.1020%  |      |
| 66      | 0     | 7.6086%  |      |
| 67      | 0     | 6.9977%  |      |
| 68      | 0     | 6.5529%  |      |
| 69      | 0     | 5.9919%  |      |
| 70      | 0     | 5.5936%  |      |
| 71      | 1     | 5.1194%  |      |
| 72      | 0     | 4.8034%  |      |
| 73      | 0     | 4.3365%  |      |
| 74      | 0     | 4.0248%  |      |
| 75      | 0     | 3.6037%  |      |
| 76      | 0     | 3.3322%  |      |
| 77      | 0     | 2.9550%  |      |
| 78      | 0     | 2.7211%  |      |
| 79      | 0     | 2.3859%  |      |
| 80      | 0     | 2.1868%  |      |
| 81      | 0     | 1.8918%  |      |
| 82      | 0     | 1.7251%  |      |
| 83      | 0     | 1.4682%  |      |
| 84      | 0     | 1.3311%  |      |
| 85      | 0     | 1.1102%  |      |
| 86      | 0     | 0.9996%  |      |
| 87      | 0     | 0.8126%  |      |
| 88      | 0     | 0.7258%  |      |
| 89      | 0     | 0.5707%  |      |
| 90      | 0     | 0.5048%  |      |
| 91      | 0     | 0.3794%  |      |
| 92      | 0     | 0.3314%  |      |
| 93      | 0     | 0.2334%  |      |
| 94      | 0     | 0.2004%  |      |
| 95      | 0     | 0.1276%  |      |
| 96      | 0     | 0.1065%  |      |
| 97      | 0     | 0.0568%  |      |
| 98      | 0     | 0.0444%  |      |
| 99      | 0     | 0.0156%  |      |
| 100     | 1     | 0.0074%  |      |

| Arrival | Elves | Average win rate |
| ------- | ----- | ---------------- |
| 1-10    | 123   | 28.2%            |
| 11-20   | 108   | 38.97%           |
| 21-30   | 43    | 38.98%           |
| 31-40   | 35    | 33.84%           |
| 41-50   | 8     | 23.49%           |
| 51-60   | 5     | 13.83%           |
| 61-70   | 0     | —                |
| 71-80   | 1     | 5.08%            |
| 81-90   | 0     | —                |
| 91-100  | 1     | 0%               |
