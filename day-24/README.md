# Day 24, 24 Dec — Santa's Gift Wall

Set by Madhav

On Christmas Eve Santa hangs the last gifts on the workshop wall: **20** gifts, **30** copies of each. Every elf has **100** gold coins to bid with, and nobody sees anyone else's bids until midnight.

**The gifts.** Gift $n$ is worth $5n$ gold coins, so gift 1 is worth **5** and gift 20 is worth **100**.

**Your bids.** Bid whole coins, at least 1, on as many gifts as you like, one bid per gift. Your bids together can't add up to more than **100**.

**Winning.** At midnight the **30** highest bids on each gift win a copy, and each winner pays their own bid. A bid that doesn't win costs nothing. If elves tie at the cutoff, the copies left go to them at random.

**Your coins.** You end with $100 + \text{value of the gifts you win} - \text{coins you pay}$.

### Example

You bid 30 on gift 8, worth 40, and 20 on gift 5, worth 25. At midnight 52 elves have bid on gift 8 and your 30 is the 18th highest, so you win a copy and pay 30. On gift 5, 30 elves bid more than 20, so you miss out and pay nothing. You end with $100 + 40 - 30 =$ **110** coins.

"Elves" means everyone who submitted today. You can change your answer twice before midnight.

## Scoring

**Advent score.** You place by the coins you end with, and your place sets your points on the points curve.

**Points curve**

$P = 30 + 70 \cdot \dfrac{1 - u}{1 + 2u}$, where $u$ is the share ahead of you

| Rank    | Points  |
| ------- | ------- |
| 1st     | 100     |
| You     | 85.09   |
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

| Coins at the end | Place       | Points |
| ---------------- | ----------- | ------ |
| 213              | 25th of 297 | +85.1  |

You won 3 copies (gift 11, worth 55; gift 15, worth 75; gift 16, worth 80) for 97 coins.

## Results

| Answers | Most coins | Median | Won nothing | Copies won, average |
| ------- | ---------- | ------ | ----------- | ------------------- |
| 297     | 240        | 150    | 75 (25%)    | 2.02                |

**Winning bids on each gift, lowest to highest**

| Gift | Paper  | Ribbon | Your bid      | Worth | Winning bids |
| ---- | ------ | ------ | ------------- | ----- | ------------ |
| 1    | Red    | Silver | ~~1~~         | 5     | 1 to 5       |
| 2    | Green  | Silver | ~~1~~         | 10    | 3 to 26      |
| 3    | Purple | Silver |               | 15    | 5 to 15      |
| 4    | Blue   | Silver | ~~1~~         | 20    | 7 to 34      |
| 5    | Pink   | Silver |               | 25    | 9 to 24      |
| 6    | Purple | Silver |               | 30    | 10 to 40     |
| 7    | Blue   | Silver |               | 35    | 16 to 33     |
| 8    | Pink   | Silver |               | 40    | 16 to 31     |
| 9    | Red    | Silver |               | 45    | 19 to 45     |
| 10   | Green  | Silver |               | 50    | 15 to 49     |
| 11   | Pink   | Silver | **26** (gold) | 55    | 22 to 51     |
| 12   | Red    | Silver |               | 60    | 21 to 43     |
| 13   | Green  | Silver |               | 65    | 31 to 53     |
| 14   | Purple | Gold   |               | 70    | 27 to 61     |
| 15   | Blue   | Gold   | **34** (gold) | 75    | 31 to 58     |
| 16   | Green  | Gold   | **37** (gold) | 80    | 33 to 57     |
| 17   | Purple | Gold   |               | 85    | 35 to 68     |
| 18   | Blue   | Gold   |               | 90    | 37 to 72     |
| 19   | Pink   | Gold   |               | 95    | 30 to 91     |
| 20   | Red    | Gold   |               | 100   | 25 to 100    |

The best bids to have made against the room, sure of a copy each, were 4 on gift 2 (worth 10), 16 on gift 10 (worth 50), 22 on gift 12 (worth 60), 31 on gift 19 (worth 95), 26 on gift 20 (worth 100), ending with 316 coins.

| Coins at the end | Elves |
| ---------------- | ----- |
| Below 100        | 0     |
| 100 exactly      | 77    |
| 101 to 125       | 28    |
| 126 to 150       | 52    |
| 151 to 175       | 57    |
| Above 175        | 83    |

| Gifts bid on | Elves | Average coins |
| ------------ | ----- | ------------- |
| 1 gift       | 7     | 111.14        |
| 2 or 3       | 84    | 165.45        |
| 4 to 6       | 108   | 160.45        |
| 7 or more    | 98    | 128.52        |
