# Day 18, 18 Dec — The Candy Cane Lane Christmas Market

Set by Sastikaa

Candy Cane Lane runs from **position 1 to position 100**, and tonight it hosts the Christmas market. Every elf opens one business selling either cocoa or cookies. Customers walk to the nearest stall selling what they want, so where you set up decides how many customers you get.

**Your choice.** A product, ☕ **cocoa** or 🍪 **cookies**, and a position: a whole number from **1 to 100**, or **D** for Home Delivery.

**The customers.** Every position on the lane has its own customers:

| Product    | Customers per position | Each customer pays |
| ---------- | ---------------------- | ------------------ |
| ☕ Cocoa   | 10                     | 3 coins            |
| 🍪 Cookies | 6                      | 6 coins            |

Each customer buys **once**, from the **nearest stall selling their product**. If two or more stalls are equally near, the customer's money is split equally between them, so stalls at the same position share their customers equally.

_Example._ You sell cookies at position 40, and the nearest other cookie stalls are at 36 and 44. You get every cookie customer at positions 39 to 41, plus half of those at 38 and at 42, which are tied. That's 4 positions' worth, times 36 coins, so **144 coins**.

**Home Delivery.** Instead of a position, you can enter **D**. You don't set up a stall on the lane. Any customer whose **nearest stall selling their product is more than 2 positions away** orders delivery instead of walking, and those customers are split equally among **all the delivery elves selling that product**. If nobody delivers a product, its customers always walk to the nearest stall, however far away it is.

**The parade.** There is a **50% chance** that Santa's parade comes down the lane. If it does, positions **61 to 80** get **three times as many customers** of both products, including customers who order delivery. Whether the parade comes is decided by one random draw after all the answers are in.

## Scoring

**Advent score.** You place by your total sales in coins, and your place sets your points on the points curve.

**Points curve**

$P = 30 + 70 \cdot \dfrac{1 - u}{1 + 2u}$, where $u$ is the share ahead of you

| Rank    | Points  |
| ------- | ------- |
| 1st     | 100     |
| Top 10% | 82.5    |
| Top 20% | 70      |
| You     | 69.73   |
| Top 30% | 60.625  |
| Top 40% | 53.3333 |
| Top 50% | 47.5    |
| Top 60% | 42.7273 |
| Top 70% | 38.75   |
| Top 80% | 35.3846 |
| Top 90% | 32.5    |
| Last    | 30      |

---

| Sales | Place       | Points |
| ----- | ----------- | ------ |
| 45    | 52nd of 317 | +69.7  |

You sold cocoa at 46 and took 45 coins. Ahead of 239, level with 26, behind 51.

## Results

| Answers | Elves | Best  | Median |
| ------- | ----- | ----- | ------ |
| 317     | 317   | 142.5 | 25     |

🎺 The parade came, so positions 61 to 80 had three times the customers. The top seller sold cocoa at 61, and took 142.5 coins.

Without the parade the best would have been 108 and the median 15.

Stalls by position, ☕ cocoa above the line and 🍪 cookies below, yours in purple. The parade stretch is shaded.

|     | ☕ Cocoa | 🍪 Cookies | Parade |     |
| --- | -------- | ---------- | ------ | --- |
| 1   | 0        | 1          |        |     |
| 2   | 2        | 1          |        |     |
| 3   | 2        | 2          |        |     |
| 4   | 0        | 2          |        |     |
| 5   | 1        | 0          |        |     |
| 6   | 0        | 2          |        |     |
| 7   | 1        | 0          |        |     |
| 8   | 1        | 1          |        |     |
| 9   | 0        | 2          |        |     |
| 10  | 0        | 0          |        |     |
| 11  | 0        | 2          |        |     |
| 12  | 1        | 0          |        |     |
| 13  | 0        | 1          |        |     |
| 14  | 1        | 2          |        |     |
| 15  | 0        | 2          |        |     |
| 16  | 0        | 4          |        |     |
| 17  | 3        | 1          |        |     |
| 18  | 2        | 1          |        |     |
| 19  | 1        | 2          |        |     |
| 20  | 1        | 0          |        |     |
| 21  | 0        | 0          |        |     |
| 22  | 1        | 1          |        |     |
| 23  | 1        | 1          |        |     |
| 24  | 1        | 0          |        |     |
| 25  | 1        | 3          |        |     |
| 26  | 1        | 3          |        |     |
| 27  | 3        | 4          |        |     |
| 28  | 3        | 6          |        |     |
| 29  | 1        | 0          |        |     |
| 30  | 0        | 1          |        |     |
| 31  | 2        | 0          |        |     |
| 32  | 2        | 1          |        |     |
| 33  | 0        | 1          |        |     |
| 34  | 3        | 5          |        |     |
| 35  | 2        | 2          |        |     |
| 36  | 0        | 0          |        |     |
| 37  | 2        | 1          |        |     |
| 38  | 0        | 2          |        |     |
| 39  | 0        | 0          |        |     |
| 40  | 0        | 1          |        |     |
| 41  | 1        | 2          |        |     |
| 42  | 1        | 0          |        |     |
| 43  | 1        | 0          |        |     |
| 44  | 0        | 1          |        |     |
| 45  | 1        | 1          |        |     |
| 46  | 2        | 2          |        | You |
| 47  | 0        | 0          |        |     |
| 48  | 0        | 2          |        |     |
| 49  | 0        | 1          |        |     |
| 50  | 0        | 0          |        |     |
| 51  | 0        | 0          |        |     |
| 52  | 0        | 0          |        |     |
| 53  | 0        | 0          |        |     |
| 54  | 3        | 2          |        |     |
| 55  | 1        | 1          |        |     |
| 56  | 0        | 0          |        |     |
| 57  | 1        | 0          |        |     |
| 58  | 1        | 2          |        |     |
| 59  | 0        | 1          |        |     |
| 60  | 0        | 0          |        |     |
| 61  | 1        | 3          | Yes    |     |
| 62  | 0        | 4          | Yes    |     |
| 63  | 3        | 8          | Yes    |     |
| 64  | 5        | 1          | Yes    |     |
| 65  | 2        | 1          | Yes    |     |
| 66  | 1        | 2          | Yes    |     |
| 67  | 1        | 7          | Yes    |     |
| 68  | 3        | 2          | Yes    |     |
| 69  | 0        | 2          | Yes    |     |
| 70  | 3        | 7          | Yes    |     |
| 71  | 0        | 3          | Yes    |     |
| 72  | 2        | 4          | Yes    |     |
| 73  | 6        | 4          | Yes    |     |
| 74  | 4        | 6          | Yes    |     |
| 75  | 1        | 2          | Yes    |     |
| 76  | 3        | 0          | Yes    |     |
| 77  | 2        | 4          | Yes    |     |
| 78  | 3        | 3          | Yes    |     |
| 79  | 3        | 5          | Yes    |     |
| 80  | 1        | 3          | Yes    |     |
| 81  | 0        | 0          |        |     |
| 82  | 0        | 0          |        |     |
| 83  | 2        | 0          |        |     |
| 84  | 1        | 2          |        |     |
| 85  | 1        | 1          |        |     |
| 86  | 3        | 4          |        |     |
| 87  | 1        | 1          |        |     |
| 88  | 0        | 1          |        |     |
| 89  | 1        | 0          |        |     |
| 90  | 2        | 0          |        |     |
| 91  | 2        | 1          |        |     |
| 92  | 6        | 6          |        |     |
| 93  | 5        | 2          |        |     |
| 94  | 6        | 5          |        |     |
| 95  | 1        | 0          |        |     |
| 96  | 1        | 1          |        |     |
| 97  | 1        | 0          |        |     |
| 98  | 3        | 0          |        |     |
| 99  | 1        | 1          |        |     |
| 100 | 0        | 0          |        |     |

|                | Elves | Delivery | Best  | Median | Unsold |
| -------------- | ----- | -------- | ----- | ------ | ------ |
| ☕ Cocoa (you) | 139   | 7 (90)   | 142.5 | 25     | 0      |
| 🍪 Cookies     | 178   | 9 (0)    | 108   | 21.6   | 0      |

Delivery shows the delivery elves and, in brackets, the coins they shared. Unsold coins had nobody to buy from.

One more elf selling cocoa at 49 would have taken 120 coins against tonight's room.
