# Day 11, 11 Dec — The Cookie Jar

Set by Sastikaa

Mrs. Claus has baked a jar of cookies for the elves. Nobody counted them, but everyone knows how she fills it: she rolls **ten fair 6-sided dice** and puts in that many cookies.

$$
N = \text{sum of 10 dice}
$$

So the jar holds anywhere from 10 to 60 cookies, 35 on average.

**Your guess.** Submit one whole number from **10 to 60**.

**Who gets the jar.** The jar goes to the **highest guess that doesn't exceed $N$**. Everyone who submitted that guess shares the $N$ cookies equally. If every guess is above $N$, nobody gets the jar.

_Example._ The guesses are 30, 33, 33 and 41, and the jar holds 35. 41 is too high, so 33 is the highest guess that fits: the two elves who guessed 33 get 17.5 cookies each. Had the jar held 32, the elf who guessed 30 would have taken all 32.

**The bake-off.** Mrs. Claus refills the jar and plays it again **10,000 times** with everyone's same guesses.

Answer between 10 and 60.

## Scoring

**Advent score.** Your Advent score is your rank on cookies among everyone who played:

$$
\text{Advent score} = 100 \times \frac{\text{players you beat} + \tfrac12 \times \text{players you tie}}{\text{players} - 1}
$$

Day 11 was scored this way, before the points curve. From day 13, your place sets your points.

---

| Cookies | Place        | Points |
| ------- | ------------ | ------ |
| 1,023.4 | 129th of 408 | +66.6  |

You guessed 31. Ahead of 263, level with 16, behind 128.

## Results

| Answers | Most cookies | Median cookies |
| ------- | ------------ | -------------- |
| 408     | 2,862.6      | 700.5          |

|     | Cookies for one more elf on each guess | People on each guess |            |
| --- | -------------------------------------- | -------------------- | ---------- |
| 10  | 123.05                                 | 0                    |            |
| 11  | 123.05                                 | 0                    |            |
| 12  | 123.03                                 | 0                    |            |
| 13  | 122.92                                 | 0                    |            |
| 14  | 122.45                                 | 0                    |            |
| 15  | 120.80                                 | 0                    |            |
| 16  | 115.83                                 | 0                    |            |
| 17  | 102.61                                 | 0                    |            |
| 18  | 70.73                                  | 0                    |            |
| 19  | 72.93                                  | 1                    |            |
| 20  | 140.95                                 | 1                    |            |
| 21  | 1,429.96                               | 1                    |            |
| 22  | 2,346.13                               | 0                    |            |
| 23  | 1,458.64                               | 0                    |            |
| 24  | 1,908.38                               | 2                    |            |
| 25  | 3,436.65                               | 0                    | Best guess |
| 26  | 550.09                                 | 8                    |            |
| 27  | 1,370.88                               | 4                    |            |
| 28  | 1,014.96                               | 8                    |            |
| 29  | 1,466.58                               | 7                    |            |
| 30  | 2,077.04                               | 6                    |            |
| 31  | 966.58                                 | 17                   | You        |
| 32  | 1,005.93                               | 19                   |            |
| 33  | 2,044.74                               | 10                   |            |
| 34  | 1,520.07                               | 15                   |            |
| 35  | 1,496.62                               | 16                   |            |
| 36  | 1,170.54                               | 21                   |            |
| 37  | 681.58                                 | 36                   |            |
| 38  | 419.14                                 | 56                   |            |
| 39  | 465.71                                 | 46                   |            |
| 40  | 1,211.61                               | 15                   |            |
| 41  | 502.65                                 | 32                   |            |
| 42  | 806.00                                 | 16                   |            |
| 43  | 376.42                                 | 28                   |            |
| 44  | 558.55                                 | 14                   |            |
| 45  | 687.33                                 | 8                    |            |
| 46  | 877.25                                 | 4                    |            |
| 47  | 425.81                                 | 6                    |            |
| 48  | 322.73                                 | 5                    |            |
| 49  | 399.62                                 | 2                    |            |
| 50  | 352.38                                 | 1                    |            |
| 51  | 252.69                                 | 2                    |            |
| 52  | 366.55                                 | 0                    |            |
| 53  | 162.22                                 | 0                    |            |
| 54  | 62.82                                  | 0                    |            |
| 55  | 18.21                                  | 0                    |            |
| 56  | 4.67                                   | 1                    |            |
| 57  | 2.71                                   | 0                    |            |
| 58  | 0.64                                   | 0                    |            |
| 59  | 0.11                                   | 0                    |            |
| 60  | 0.01                                   | 0                    |            |

One more elf guessing 25 would have won 3,436.7 cookies against this room. 0.07% of jars went to nobody.

### Most common answers

|     |     |
| --- | --- |
| 38  | 56  |
| 39  | 46  |
| 37  | 38  |
| 41  | 32  |
| 43  | 28  |
