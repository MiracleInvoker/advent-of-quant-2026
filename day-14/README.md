# Day 14, 14 Dec — The Snow Fort Siege

Set by Advik

Ten snow forts stand in a row on the meadow behind the workshop, and tonight every elf lays siege to every other elf, one at a time. The bigger forts hold more candy canes, and the workshop will lend you extra snow soldiers, for a price.

**The forts.** Fort $n$ holds **$n$** candy canes, so fort 1 holds 1 and fort 10 holds 10, **55** in all.

**Your army.** You have **100** snow soldiers. Split them over the 10 forts in whole numbers. You must send all 100.

**Reinforcements.** You may hire more soldiers from the workshop at **0.25** candy canes each. You pay for them in every siege you fight.

**Each siege.** You and one other elf meet at every fort. Whoever has more soldiers at a fort takes its candy canes. A tie splits them evenly. If neither of you sent anyone, nobody gets them. A siege is worth

$$
\text{candy canes you take} - 0.25 \times \text{soldiers you hired}
$$

_Example._ You hire 10 soldiers and send 110. Against one elf you take forts 3, 7, 8 and 9 and tie fort 10: $3 + 7 + 8 + 9 + 5 = 32$ candy canes, minus $0.25 \times 10 = 2.5$, so that siege is worth **29.5**.

**Everyone against everyone.** At midnight every pair of elves fights one siege. Your total is the sum over all your sieges.

## Scoring

**Advent score.** You place by your total candy canes over every siege, less what your reinforcements cost, and your place sets your points on the points curve.

**Points curve**

$P = 30 + 70 \cdot \dfrac{1 - u}{1 + 2u}$, where $u$ is the share ahead of you

| Rank    | Points  |
| ------- | ------- |
| 1st     | 100     |
| Top 10% | 82.5    |
| You     | 71.49   |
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

| Candy canes | Place       | Points |
| ----------- | ----------- | ------ |
| 8,775.25    | 72nd of 382 | +71.5  |

You sent 2, 1, 1, 1, 2, 22, 26, 29, 34, 21. You took 12,490 candy canes over 381 sieges, and your 39 hired soldiers cost 3,714.75. Ahead of 310, level with 0, behind 71.

## Results

| Answers | Elves | Best      | Median   |
| ------- | ----- | --------- | -------- |
| 382     | 382   | 10,082.75 | 7,463.75 |

| Fort    | 1   | 2   | 3   | 4   | 5    | 6    | 7    | 8    | 9    | 10   |
| ------- | --- | --- | --- | --- | ---- | ---- | ---- | ---- | ---- | ---- |
| You     | 2   | 1   | 1   | 1   | 2    | 22   | 26   | 29   | 34   | 21   |
| Best    | 2   | 2   | 2   | 3   | 2    | 1    | 25   | 31   | 32   | 3    |
| Average | 1.7 | 2.9 | 4.5 | 8.3 | 11.4 | 15.1 | 19.2 | 22.2 | 24.6 | 24.0 |

The night's best hired 3 soldiers and finished on 10,082.75 candy canes.

| Hired  | Elves | Average candy canes |
| ------ | ----- | ------------------- |
| None   | 62    | 7,205.16            |
| 1-10   | 67    | 6,940.76            |
| 11-25  | 71    | 7,154.52            |
| 26-50  | 74    | 7,152.79            |
| 51-100 | 96    | 7,897.87            |
