# Day 8, 8 Dec — The North Pole Gift Rush

Set by Shashwat

Santa's workshop has loaded its sleighs, and the spare gifts are stacked in piles across the North Pole. Every elf gets to grab from them. When elves crowd the same pile, they have to share it.

**Your choice.** Put **two shares** on the piles: two different piles, or the same pile twice to double-dip and take two shares of it. Each pile's candy canes are split equally among all shares placed on it. If 100 shares land on a pile of 4,000, each share gets 40.

| Pile                          | Candy canes |
| ----------------------------- | ----------- |
| 🚂 **A.** Toy Train Stack     | 5,000       |
| 🧸 **B.** Teddy Bear Mountain | 4,000       |
| 🎲 **C.** Board Game Heap     | 3,000       |
| 🧩 **D.** Puzzle Pile         | 2,500       |
| 🧦 **E.** Sock Drawer         | 2,000       |
| 🍰 **F.** Fruitcake Corner    | 1,500       |
| 🪨 **G.** Lump of Coal Bin    | 1,000       |

**Special piles**

- 🎁 **S. Santa's Secret Sack.** Its size depends on how many players reach into it: **10,000** if 10% of players or fewer, **4,500** if more than 10% and up to 20%, **1,500** if more than 20%. A player who double-dips here still counts once toward these limits, but takes two shares.
- 🗼 **T. The Tottering Tower: 6,000.** The biggest regular pile, but badly stacked. If the Tower ends up with at least as many shares as every other pile, Sack included (so a tie for most counts), it topples and pays 0.

**Bonuses**

- ⭐ **Road Less Sleighed, +25.** Both your shares land on the two least-shared piles from A to G. If you double-dip, your pile must be one of those two. A pile tied with the second-least-shared pile also counts, and an empty pile counts as least-shared.
- 🔮 **Elf Intuition, up to +20.** Predict how many players reach into Santa's Sack. If you predict $g$ and $s$ players actually reach in:

$$
\text{Elf Intuition} = \max\left(0,\ 20 - \left\lfloor \frac{|g - s|}{5} \right\rfloor\right)
$$

For example, predict 60 when answer is 73: off by 13, so $20 - 2 = 18$.

## Scoring

**Scoring.** Your raw score is your candy canes plus any bonuses. Your Advent score is your rank on raw score among everyone who played:

$$
\text{Advent score} = 100 \times \frac{\text{players you beat} + \tfrac{1}{2} \times \text{players you tie}}{\text{players} - 1}
$$

Day 8 was scored this way, before the points curve. From day 13, your place sets your points.

---

| Your haul | Place        | Points |
| --------- | ------------ | ------ |
| 84.1      | 197th of 460 | +57.3  |

67.1 candy canes, Elf Intuition +17. Ahead of 263, level with 0, behind 196.

## Results

| Answers | Best haul | Median haul |
| ------- | --------- | ----------- |
| 460     | 135.4     | 80.4        |

68 of 460 players reached into the Sack (14.8%). The Tower stood.

| Pile                                    | Canes | Shares | Per share | You |
| --------------------------------------- | ----- | ------ | --------- | --- |
| 🚂 A. Toy Train Stack                   | 5,000 | 102    | 49        | 1   |
| 🧸 B. Teddy Bear Mountain               | 4,000 | 121    | 33.1      |     |
| 🎲 C. Board Game Heap                   | 3,000 | 120    | 25        |     |
| 🧩 D. Puzzle Pile                       | 2,500 | 138    | 18.1      | 1   |
| 🧦 E. Sock Drawer                       | 2,000 | 116    | 17.2      |     |
| 🍰 F. Fruitcake Corner ★ (least shared) | 1,500 | 81     | 18.5      |     |
| 🪨 G. Lump of Coal Bin ★ (least shared) | 1,000 | 38     | 26.3      |     |
| 🎁 S. Santa's Secret Sack               | 4,500 | 78     | 57.7      |     |
| 🗼 T. The Tottering Tower               | 6,000 | 126    | 47.6      |     |

★ Least shared: Road Less Sleighed

**Best haul sent**

S twice, Sack guess 68: 135.4

**Best for one more elf, its shares counted**

S twice, perfect Sack guess: 132.5

### Most common picks

|         |     |
| ------- | --- |
| E twice | 33  |
| A + B   | 30  |
| D twice | 26  |
| D + E   | 23  |
| A + T   | 22  |
