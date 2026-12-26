# Day 22, 22 Dec — The Reindeer Auction

Set by Ridhi

Santa is auctioning sacks of golden carrots, and every elf bids for their own reindeer. Each sack holds **100** carrots and goes to the higher bid. The catch: both elves pay what they bid, win or lose.

**Your bid.** Pick one whole number of carrots from **0** to **100**. You bid the same in every auction.

**Each auction.** You and one other elf bid at the same time, without seeing each other's bid.

- The higher bid takes the sack: you get 100 carrots and pay your bid, so you net $100 - b$.
- The lower bid gets nothing and still pays, so it nets $-b$.
- Equal bids split the sack, 50 carrots each, and both pay, so each nets $50 - b$.

### Example

You bid 60 and the other elf bids 40. You take the sack and pay 60, so you net **+40**. The other elf pays 40 for nothing and nets **−40**.

If you had both bid 60, you would each get 50 carrots and pay 60, so you'd each net **−10**.

**Everyone against everyone.** At midnight every pair of elves holds one auction. Your score is your average net carrots per auction.

"Elves" means everyone who submitted today. You can change your answer twice before midnight.

Answer between 0 and 100.

## Scoring

**Advent score.** You place by your average net carrots per auction, and your place sets your points on the points curve.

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
| You     | 43.08   |
| Top 60% | 42.7273 |
| Top 70% | 38.75   |
| Top 80% | 35.3846 |
| Top 90% | 32.5    |
| Last    | 30      |

---

| Net per auction | Place        | Points |
| --------------- | ------------ | ------ |
| +8.35           | 174th of 295 | +43.1  |

You bid 9. You took 50 sacks, split 2 and lost 242.

## Results

| Answers | Best   | Median | Average bid |
| ------- | ------ | ------ | ----------- |
| 295     | +21.24 | +9.6   | 39.6        |

The best bid made was 24 (3 elves), netting +21.24 an auction. Against this room, the best bid anyone could have made was 24, netting +21.25.

|     |     |      |
| --- | --- | ---- |
| 0   | 6   |      |
| 1   | 6   |      |
| 2   | 5   |      |
| 3   | 8   |      |
| 4   | 7   |      |
| 5   | 2   |      |
| 6   | 5   |      |
| 7   | 2   |      |
| 8   | 9   |      |
| 9   | 3   | You  |
| 10  | 2   |      |
| 11  | 17  |      |
| 12  | 9   |      |
| 13  | 6   |      |
| 14  | 8   |      |
| 15  | 1   |      |
| 16  | 12  |      |
| 17  | 3   |      |
| 18  | 2   |      |
| 19  | 3   |      |
| 20  | 1   |      |
| 21  | 6   |      |
| 22  | 3   |      |
| 23  | 6   |      |
| 24  | 3   | Best |
| 25  | 0   |      |
| 26  | 6   |      |
| 27  | 0   |      |
| 28  | 5   |      |
| 29  | 1   |      |
| 30  | 0   |      |
| 31  | 3   |      |
| 32  | 4   |      |
| 33  | 0   |      |
| 34  | 1   |      |
| 35  | 1   |      |
| 36  | 0   |      |
| 37  | 0   |      |
| 38  | 1   |      |
| 39  | 1   |      |
| 40  | 2   |      |
| 41  | 0   |      |
| 42  | 0   |      |
| 43  | 2   |      |
| 44  | 2   |      |
| 45  | 2   |      |
| 46  | 0   |      |
| 47  | 0   |      |
| 48  | 1   |      |
| 49  | 1   |      |
| 50  | 3   |      |
| 51  | 4   |      |
| 52  | 4   |      |
| 53  | 5   |      |
| 54  | 0   |      |
| 55  | 1   |      |
| 56  | 7   |      |
| 57  | 4   |      |
| 58  | 0   |      |
| 59  | 2   |      |
| 60  | 3   |      |
| 61  | 8   |      |
| 62  | 4   |      |
| 63  | 2   |      |
| 64  | 2   |      |
| 65  | 6   |      |
| 66  | 2   |      |
| 67  | 6   |      |
| 68  | 3   |      |
| 69  | 2   |      |
| 70  | 2   |      |
| 71  | 4   |      |
| 72  | 2   |      |
| 73  | 2   |      |
| 74  | 2   |      |
| 75  | 0   |      |
| 76  | 3   |      |
| 77  | 2   |      |
| 78  | 1   |      |
| 79  | 4   |      |
| 80  | 3   |      |
| 81  | 4   |      |
| 82  | 2   |      |
| 83  | 4   |      |
| 84  | 0   |      |
| 85  | 1   |      |
| 86  | 2   |      |
| 87  | 1   |      |
| 88  | 1   |      |
| 89  | 0   |      |
| 90  | 0   |      |
| 91  | 1   |      |
| 92  | 2   |      |
| 93  | 0   |      |
| 94  | 1   |      |
| 95  | 0   |      |
| 96  | 2   |      |
| 97  | 1   |      |
| 98  | 0   |      |
| 99  | 6   |      |
| 100 | 6   |      |

Elves by bid, yours in gold.

| Most common bids | Elves | Net per auction |
| ---------------- | ----- | --------------- |
| 11               | 17    | +10.43          |
| 16               | 12    | +18.52          |
| 8                | 9     | +7.31           |
| 12               | 9     | +13.85          |
| 3                | 8     | +3.97           |
| 14               | 8     | +16.78          |

| Bids   | Elves | Average net |
| ------ | ----- | ----------- |
| 0-9    | 53    | +4.67       |
| 10-19  | 63    | +14.98      |
| 20-29  | 31    | +20.46      |
| 30-39  | 11    | +18.34      |
| 40-49  | 10    | +11.17      |
| 50-59  | 30    | +8.07       |
| 60-69  | 38    | +9.53       |
| 70-79  | 22    | +9.39       |
| 80-89  | 18    | +7.76       |
| 90-100 | 19    | −0.53       |
