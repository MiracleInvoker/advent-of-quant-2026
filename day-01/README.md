# Day 1, 1 Dec — Nine elevenths

Set by Kevin

Pick a number from **0 to 100**. Decimals are allowed.

At midnight we take the average of everyone's picks and multiply it by 9/11. That's the target:

$$
T = \frac{9}{11} \times \text{average of all picks}
$$

The closer your pick is to $T$, the more points you score. Hitting it exactly scores 100.

Answer between 0 and 100.

## Scoring

**Advent score.** The closer your pick $g$ is to the target $T$, the more you score:

$$
100\left(1 - \frac{|g - T|}{D}\right), \qquad D = \max(T - \text{min},\ \text{max} - T)
$$

where min and max are the allowed range, here 0 and 100, so $D$ is the farthest any pick could be from $T$. Hitting $T$ scores 100 and the farthest possible pick 0.

Day 1 was scored this way, before the points curve. From day 13, your place sets your points.

---

| Your answer | Target | Points |
| ----------- | ------ | ------ |
| 24          | 17.767 | +92.4  |

211th of 634

## Results

| Answers | Mean   | Median |
| ------- | ------ | ------ |
| 634     | 21.715 | 20.465 |

**Answers**

|        |     |        |
| ------ | --- | ------ |
| 0–5    | 89  |        |
| 5–10   | 52  |        |
| 10–15  | 68  |        |
| 15–20  | 81  | Target |
| 20–25  | 108 | You    |
| 25–30  | 74  |        |
| 30–35  | 59  |        |
| 35–40  | 20  |        |
| 40–45  | 43  |        |
| 45–50  | 11  |        |
| 50–55  | 11  |        |
| 55–60  | 7   |        |
| 60–65  | 3   |        |
| 65–70  | 2   |        |
| 70–75  | 0   |        |
| 75–80  | 0   |        |
| 80–85  | 1   |        |
| 85–90  | 1   |        |
| 90–95  | 0   |        |
| 95–100 | 4   |        |

### Most common answers

|     |     |
| --- | --- |
| 0   | 52  |
| 20  | 22  |
| 22  | 21  |
| 18  | 20  |
| 25  | 18  |

## Explanation

If everyone picked at random, the average would be about 50 and the target about 41. But anyone can reason one step further, and the room reasons with them.

No target can be above $\tfrac{9}{11} \times 100 \approx 81.8$, so a pick above that never wins. Once nobody picks above 81.8, the target can't be above about 66.9, then 54.8, and so on. Repeat this forever and you reach **0**: if everyone reasons all the way, everyone picks 0 and the target is 0. That's the Nash equilibrium.

Real rooms stop after a step or two. One step lands near 41, two near 33.5, three near 27.4. The winning pick depends on how far _this_ room actually reasoned, and tonight's average and target are shown above.
