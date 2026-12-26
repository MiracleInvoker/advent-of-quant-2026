# Day 2, Santa's Gift Delivery: 27 points and three cheap scouts

**5th of 582, 455 wins, 7 draws, 119 losses, 78.9 points.** The night's best was 81.5. The organisers, who have every entry, later searched for the best possible reply and published one worth 81.9.

You split 100 reindeer over seven regions worth 1, 2, 3, 5, 8, 13 and 21 points. Whoever sends more to a region takes its points, and a tie gives them to nobody. The total is 53, so **27 wins the match**, and nothing above 27 counts.

| Region (points)     | Antarctica (1) | Australia (2) | Europe (3) | S. America (5) | N. America (8) | Africa (13) | Asia (21) |
| ------------------- | -------------- | ------------- | ---------- | -------------- | -------------- | ----------- | --------- |
| **Mine**            | 6              | 6             | 11         | 1              | 1              | 2           | 73        |
| 1st that night      | 5              | 0             | 0          | 20             | 1              | 1           | 73        |
| Organisers' best    | 5              | 0             | 0          | 18             | 2              | 2           | 73        |

**Win Asia, then buy the last 6 points as cheaply as possible.** All three plans reach exactly 27 with 73 on Asia. Mine adds 1 + 2 + 3, and theirs add 1 + 5. Mine needs four regions to go right and theirs need three.

![Reindeer sent to Asia by the whole room, and the score of each variant](./img/plans.png)

**Why 73?** It wins Asia against about 88% of the room. The entries thin out quickly above 75, so more reindeer buy few extra wins, while going down to 67 runs into a crowd. In rooms I [rebuilt from the published counts](../METHOD.md), moving Asia to 67 drops my plan to about 71 points and 79 drops it to about 73.

**The scouts.** The 1, 1 and 2 reindeer on South America, North America and Africa look like leftovers. But 17% of elves sent nobody to South America and 11% nobody to North America, and one reindeer beats zero. Africa got two, which beats the elves who sent one as well as the 15% who sent none, about 24% in all in the rebuilt rooms. Those wins rescue matches where part of the plan fails. Without them my plan loses roughly 4 to 9 points, more than the gap between me and first.

**What cost me the last 3 points:** needing four regions. 18 on South America already beats more than 83% of the room there, so 23 reindeer buy those 6 points in two regions. I spent the same 23 on three. In the rebuilt rooms the three-region plan scores about 78 with no scouts at all, and with scouts it is the plan that won the night.

The rooms come from [`analysis/fit.py`](./analysis/fit.py) (seeds 1 to 8), and [`analysis/compare.py`](./analysis/compare.py) scores the variants.
