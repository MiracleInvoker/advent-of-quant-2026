# Day 17, 17 Dec — The Reindeer Fly-Off

Set by Dharma

Santa is choosing the reindeer for Christmas Eve, and tonight they fly in threes. The higher a reindeer climbs, the better it looks. But a bank of fog hangs somewhere over the North Pole, and a reindeer that climbs into it is lost.

**Your height.** Each flight, you choose how high your reindeer climbs: a whole number from **1 to 100**.

**The fog.** The fog starts at a height $C$, a whole number from 1 to 100, every height equally likely. Nobody knows it. A reindeer that climbs above $C$ is lost and scores **0**. A reindeer at exactly $C$ is fine.

**Each flight.** Three reindeer fly at once. Of those not lost, the highest scores **2** and the next **1**. So if one reindeer is lost, the other two score 2 and 1, and if two are lost, the last one scores 2. Reindeer at the same height are put in order at random.

_Example._ The fog is at 60 and the three reindeer climb to 70, 45 and 30. The one at 70 is lost and scores 0, the one at 45 scores 2 and the one at 30 scores 1.

**Two flights.** The same three reindeer fly twice, under the same fog. After the first flight you hear only whether yours was the **lowest**, **middle** or **highest** of the three, by height. So you choose four heights: your first, and your second for each thing you might hear.

**Everyone against everyone.** At midnight Santa runs the fly-off many times, with your reindeer against different pairs of other elves' reindeer and the fog at different heights. Your score is your average total over the two flights, from 0 to 4.

## Scoring

**Advent score.** You place by your average score, and your place sets your points on the points curve.

**Points curve**

$P = 30 + 70 \cdot \dfrac{1 - u}{1 + 2u}$, where $u$ is the share ahead of you

| Rank    | Points  |
| ------- | ------- |
| 1st     | 100     |
| You     | 86.71   |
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

---

| Average score | Place       | Points |
| ------------- | ----------- | ------ |
| 1.70          | 26th of 346 | +86.7  |

You flew 53 first, then 6 after lowest, 8 after middle and 51 after highest. That scored 0.82 on the first flight and 0.89 on the second, out of 2 each. Ahead of 320, level with 0, behind 25.

## Results

| Answers | Elves | Best | Median |
| ------- | ----- | ---- | ------ |
| 346     | 346   | 1.89 | 1.51   |

The room scored 0.72 on the first flight and 0.79 on the second, on average. The winner flew 56 first and averaged 1.89.

Elves by first height, yours in purple, the winner's in green

|     |     |        |
| --- | --- | ------ |
| 1   | 9   |        |
| 2   | 2   |        |
| 3   | 4   |        |
| 4   | 4   |        |
| 5   | 2   |        |
| 6   | 11  |        |
| 7   | 3   |        |
| 8   | 3   |        |
| 9   | 1   |        |
| 10  | 1   |        |
| 11  | 6   |        |
| 12  | 3   |        |
| 13  | 3   |        |
| 14  | 2   |        |
| 15  | 3   |        |
| 16  | 5   |        |
| 17  | 4   |        |
| 18  | 3   |        |
| 19  | 4   |        |
| 20  | 2   |        |
| 21  | 2   |        |
| 22  | 1   |        |
| 23  | 2   |        |
| 24  | 0   |        |
| 25  | 1   |        |
| 26  | 3   |        |
| 27  | 2   |        |
| 28  | 1   |        |
| 29  | 0   |        |
| 30  | 5   |        |
| 31  | 4   |        |
| 32  | 1   |        |
| 33  | 4   |        |
| 34  | 1   |        |
| 35  | 6   |        |
| 36  | 6   |        |
| 37  | 4   |        |
| 38  | 5   |        |
| 39  | 5   |        |
| 40  | 14  |        |
| 41  | 5   |        |
| 42  | 11  |        |
| 43  | 10  |        |
| 44  | 1   |        |
| 45  | 10  |        |
| 46  | 6   |        |
| 47  | 12  |        |
| 48  | 6   |        |
| 49  | 7   |        |
| 50  | 25  |        |
| 51  | 21  |        |
| 52  | 21  |        |
| 53  | 19  | You    |
| 54  | 11  |        |
| 55  | 6   |        |
| 56  | 5   | Winner |
| 57  | 4   |        |
| 58  | 3   |        |
| 59  | 2   |        |
| 60  | 4   |        |
| 61  | 0   |        |
| 62  | 1   |        |
| 63  | 5   |        |
| 64  | 0   |        |
| 65  | 0   |        |
| 66  | 1   |        |
| 67  | 1   |        |
| 68  | 1   |        |
| 69  | 1   |        |
| 70  | 1   |        |
| 71  | 0   |        |
| 72  | 0   |        |
| 73  | 1   |        |
| 74  | 0   |        |
| 75  | 1   |        |
| 76  | 0   |        |
| 77  | 0   |        |
| 78  | 0   |        |
| 79  | 0   |        |
| 80  | 1   |        |
| 81  | 0   |        |
| 82  | 0   |        |
| 83  | 0   |        |
| 84  | 0   |        |
| 85  | 0   |        |
| 86  | 0   |        |
| 87  | 0   |        |
| 88  | 0   |        |
| 89  | 0   |        |
| 90  | 0   |        |
| 91  | 0   |        |
| 92  | 0   |        |
| 93  | 0   |        |
| 94  | 0   |        |
| 95  | 0   |        |
| 96  | 0   |        |
| 97  | 0   |        |
| 98  | 0   |        |
| 99  | 0   |        |
| 100 | 1   |        |

|             | First | After lowest | After middle | After highest |
| ----------- | ----- | ------------ | ------------ | ------------- |
| You         | 53    | 6            | 8            | 51            |
| Winner      | 56    | 11           | 12           | 14            |
| Room median | 45    | 34.5         | 34           | 37.5          |

|        |      |      |
| ------ | ---- | ---- |
| 1-10   | 1.58 | (40) |
| 11-20  | 1.60 | (35) |
| 21-30  | 1.49 | (17) |
| 31-40  | 1.34 | (50) |
| 41-50  | 1.42 | (93) |
| 51-60  | 1.64 | (96) |
| 61-70  | 1.46 | (11) |
| 71-80  | 1.06 | (3)  |
| 81-90  | -    | (0)  |
| 91-100 | 0.81 | (1)  |

Average score by first height, with the number of elves in brackets
