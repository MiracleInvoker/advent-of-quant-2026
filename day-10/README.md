# Day 10, 10 Dec — The Gingerbread Bank Run

Set by Sastikaa

Every elf has deposited **100 gingerbread coins** in the Bank of the North Pole. The bank pays generous interest every day of Advent. But it's secretly short of reserves: once too many elves have withdrawn, it collapses, and whoever is still inside loses everything.

**1. Withdrawal day, 1 to 24.** If the bank is still standing when you withdraw, you receive

$$
\text{Payout on day } d = 100 + 20\,(d - 1)
$$

So withdrawing on day 1 pays 100, day 12 pays 320 and day 24 pays 560.

**2. Panic threshold $Y$, 0 to 100.** At the end of day 12, the bank publishes the percentage of elves who have withdrawn so far. If that percentage is more than $Y\%$ and you haven't withdrawn yet, you panic and withdraw on **day 13** instead of your planned day. Enter 100 to never panic.

**The collapse.** The bank's hidden limit $X$ is a random whole number from **30 to 70**, each equally likely, drawn secretly before the game starts. The bank collapses on the first day that the total percentage of elves who have withdrawn so far **exceeds** $X\%$.

- Elves who withdrew **before** the collapse day get their full payout.
- Elves who withdraw **on** the collapse day get half their payout.
- Elves still inside after the collapse get 0.

_Example._ $X = 45$. By the end of day 9, 40% of elves have withdrawn. On day 10, another 8% withdraw, bringing the total to 48%, which exceeds 45%. The bank collapses on day 10: those 8% get $280 \div 2 = 140$ each, and everyone planning to withdraw after day 10 gets nothing.

**Bank Examiner, up to +50.** Predict the collapse day, 1 to 24. If you predict $g$ and it collapses on day $c$:

$$
\text{Bank Examiner} = \max(0,\; 50 - 10\,|g - c|)
$$

## Scoring

**Scoring.** Your raw score is your payout plus your Bank Examiner bonus. Your Advent score is your rank on raw score among everyone who played:

$$
\text{Advent score} = 100 \times \frac{\text{players you beat} + \tfrac12 \times \text{players you tie}}{\text{players} - 1}
$$

Day 10 was scored this way, before the points curve. From day 13, your place sets your points.

---

| Raw score | Place       | Points |
| --------- | ----------- | ------ |
| 280       | 80th of 420 | +78.0  |

You withdrew on day 8, before the collapse: 240. Bank Examiner +40. Ahead of 314, level with 26, behind 79.

## Results

| Answers | Best raw score | Median raw score |
| ------- | -------------- | ---------------- |
| 420     | 310            | 170              |

🏦 The bank's limit was 52%. It collapsed on day 10, when withdrawals reached 60.95%. It fell before the day 12 notice.

Paid in full 202, half 54, nothing 164. 52 predicted day 10 exactly.

| Day           | Pays | Planned | Withdrew | So far |
| ------------- | ---- | ------- | -------- | ------ |
| 1             | 100  | 2       | 2        | 0.48%  |
| 2             | 120  | 1       | 1        | 0.71%  |
| 3             | 140  | 6       | 6        | 2.14%  |
| 4             | 160  | 1       | 1        | 2.38%  |
| 5             | 180  | 15      | 15       | 5.95%  |
| 6             | 200  | 29      | 29       | 12.86% |
| 7             | 220  | 37      | 37       | 21.67% |
| 8 (you)       | 240  | 51      | 51       | 33.81% |
| 9             | 260  | 60      | 60       | 48.1%  |
| 10 (collapse) | 140  | 54      | 54       | 60.95% |
| 11            | 0    | 51      | 51       | 73.1%  |
| 12            | 0    | 29      | 29       | 80%    |
| 13            | 0    | 11      | 11       | 82.62% |
| 14            | 0    | 16      | 16       | 86.43% |
| 15            | 0    | 18      | 18       | 90.71% |
| 16            | 0    | 7       | 7        | 92.38% |
| 17            | 0    | 10      | 10       | 94.76% |
| 18            | 0    | 8       | 8        | 96.67% |
| 19            | 0    | 1       | 1        | 96.9%  |
| 20            | 0    | 3       | 3        | 97.62% |
| 22            | 0    | 1       | 1        | 97.86% |
| 23            | 0    | 2       | 2        | 98.33% |
| 24            | 0    | 7       | 7        | 100%   |

**Best plan sent**

Day 9, panic above 100%, collapse day 10: 310, sent by 12

**Best for one more elf, its withdrawal counted**

Day 9, perfect prediction: 310

### Most common collapse predictions

|        |     |
| ------ | --- |
| Day 13 | 77  |
| Day 12 | 62  |
| Day 11 | 53  |
| Day 10 | 52  |
| Day 9  | 36  |

### Most common answers

|           |     |
| --------- | --- |
| 10,100,12 | 22  |
| 9,100,11  | 22  |
| 11,100,13 | 22  |
| 8,100,10  | 19  |
| 7,100,9   | 15  |
