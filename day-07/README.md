# Day 7, 7 Dec — Santa's Wobbly Coins

Set by Vineel

Every December, Santa's workshop mints a sack of chocolate gold coins for the stockings. This year the oven ran hot and every coin came out warped a little differently. Each one has its own probability of landing heads, $H$. Nobody knows how $H$ varies across the sack.

Santa wants every coin labelled before it goes in a stocking, so he's asked you to help. When you open today's puzzle, one coin is drawn from the sack for you. Your job is to work out its $H$.

**The Flipping Booth**

Tinsel the elf runs the Flipping Booth. Pay Tinsel, and your coin is flipped and the result shown right away. You can flip as many times as you like, one flip at a time.

Tinsel's thumb gets tired, though. The first flip of the night costs \$1. After that, **the price goes up with every flip you've already made, and with every flip any other helper makes today.** The price of your next flip is always posted before you pay, and it's guaranteed for 10 seconds.

**Wrapping Your Answer**

When you're ready, stop flipping and tie a ribbon around your guess: submit an interval $[L, U]$ with $0 \le L < U \le 1$. Your coin's true $H$ and your score are revealed at midnight. You score

$$
\text{Score} = 100 - 100 \times (\text{width} + 10 \times \text{miss})
$$

- **width** $= U - L$.
- **miss** = how far $H$ lies outside your interval (0 if $L \le H \le U$).

**You can submit only once, and flips can't be undone.**

**Profit**

$$
\text{Profit} = \text{Score} - \text{total paid to Tinsel}
$$

If you have flipped a coin, but haven't submitted your ribbon by midnight, you still pay for any flips you made.

## Scoring

**Advent Score.** Every helper who drew a coin today is ranked by Profit:

$$
\text{Advent Score} = 100 \times \frac{\text{helpers below you} + \tfrac12 \times \text{helpers level with you}}{\text{helpers} - 1}
$$

Day 7 was scored this way, before the points curve. From day 13, your place sets your points.

---

| Profit | Place        | Points |
| ------ | ------------ | ------ |
| +15.92 | 311th of 502 | +38.12 |

|           |                                     |
| --------- | ----------------------------------- |
| Your coin | H = 0.3401                          |
| Flips     | 11 (6 heads, 5 tails), paid \$29.21 |
| Ribbon    | [0.36, 0.71], scored 45.13          |

## Results

| Helpers | Best profit | Median profit |
| ------- | ----------- | ------------- |
| 502     | +82.97      | +36.33        |

**Tonight's coins, by H**

|             |     |           |
| ----------- | --- | --------- |
| 0.000-0.025 | 0   |           |
| 0.025-0.050 | 0   |           |
| 0.050-0.075 | 0   |           |
| 0.075-0.100 | 0   |           |
| 0.100-0.125 | 0   |           |
| 0.125-0.150 | 0   |           |
| 0.150-0.175 | 0   |           |
| 0.175-0.200 | 0   |           |
| 0.200-0.225 | 0   |           |
| 0.225-0.250 | 0   |           |
| 0.250-0.275 | 62  |           |
| 0.275-0.300 | 73  |           |
| 0.300-0.325 | 67  |           |
| 0.325-0.350 | 62  | Your coin |
| 0.350-0.375 | 0   |           |
| 0.375-0.400 | 0   |           |
| 0.400-0.425 | 0   |           |
| 0.425-0.450 | 0   |           |
| 0.450-0.475 | 0   |           |
| 0.475-0.500 | 0   |           |
| 0.500-0.525 | 0   |           |
| 0.525-0.550 | 0   |           |
| 0.550-0.575 | 0   |           |
| 0.575-0.600 | 0   |           |
| 0.600-0.625 | 0   |           |
| 0.625-0.650 | 0   |           |
| 0.650-0.675 | 58  |           |
| 0.675-0.700 | 65  |           |
| 0.700-0.725 | 57  |           |
| 0.725-0.750 | 58  |           |
| 0.750-0.775 | 0   |           |
| 0.775-0.800 | 0   |           |
| 0.800-0.825 | 0   |           |
| 0.825-0.850 | 0   |           |
| 0.850-0.875 | 0   |           |
| 0.875-0.900 | 0   |           |
| 0.900-0.925 | 0   |           |
| 0.925-0.950 | 0   |           |
| 0.950-0.975 | 0   |           |
| 0.975-1.000 | 0   |           |

### Average profit by ribbon width

|                |               |     |
| -------------- | ------------- | --- |
| Under 0.1      | -721259.11    | 22  |
| 0.1-0.2        | -236415735.71 | 81  |
| 0.2-0.35       | -2021.10      | 190 |
| 0.35-0.5 (you) | +36.35        | 151 |
| 0.5-0.7        | +33.25        | 12  |
| 0.7 or more    | -313.68       | 5   |

### Average profit by flips made

|            |               |     |
| ---------- | ------------- | --- |
| None       | -7.03         | 18  |
| 1-2        | +8.08         | 13  |
| 3-4        | +31.13        | 30  |
| 5-6        | +36.74        | 136 |
| 7-8        | +19.35        | 104 |
| 9-11 (you) | +19.74        | 76  |
| 12-15      | -17.54        | 55  |
| 16+        | -407765888.36 | 70  |

The night's best: 5 flips (4 heads) for \$7.03, ribbon [0.7, 0.8] around H = 0.7387, scored 90.00.

## Explanation

Each coin's $H$ was picked from this distribution: with probability $\tfrac12$ uniform on $[0.25, 0.35]$, otherwise uniform on $[0.65, 0.75]$.
