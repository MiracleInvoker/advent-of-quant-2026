# Day 2, 2 Dec — Santa's Gift Delivery

Set by Shashwat

It's Christmas Eve, and Santa must deliver presents to children across all seven continents before sunrise!

Santa has **100 reindeer** at his disposal and must distribute them across seven delivery regions:

- **Antarctica**: 1 point
- **Australia**: 2 points
- **Europe**: 3 points
- **South America**: 5 points
- **North America**: 8 points
- **Africa**: 13 points
- **Asia**: 21 points

You are one of Santa's elves, tasked with allocating all 100 reindeer across these continents using whole numbers only.

At midnight, Santa will put your allocation strategy head-to-head against every other elf's strategy, with each pair competing exactly once.

For each continent, whichever elf deploys more reindeer gets there faster and earns the Christmas points assigned to that region. If both deploy the same number, neither earns any points for that region.

Whichever elf collects more Christmas points wins the match. Equal points result in a draw.

**Note:** The website was down for part of the last few minutes before the deadline. We've decided to include the responses of the people who reached out and proved that they tried to submit before the deadline.

## Scoring

**Your Advent Score** is the share of matches you win, with draws counting as half: $100 \cdot \frac{W + D/2}{n - 1}$

where:

- $W$ = Number of matches won
- $D$ = Number of matches drawn
- $n$ = Total number of players.

Day 2 was scored this way, before the points curve. From day 13, your place sets your points.

---

| Record    | Place      | Points |
| --------- | ---------- | ------ |
| 455-7-119 | 5th of 582 | +78.9  |

Won, drawn, lost against everyone else.

## Results

| Answers | Best score |
| ------- | ---------- |
| 582     | 81.5       |

| Worth   | 1   | 2   | 3   | 5   | 8   | 13  | 21  |
| ------- | --- | --- | --- | --- | --- | --- | --- |
| Average | 3   | 2   | 4   | 9   | 19  | 19  | 44  |
| You     | 6   | 6   | 11  | 1   | 1   | 2   | 73  |

### Most common answers

|                    |     |
| ------------------ | --- |
| 0,0,0,0,0,0,100    | 8   |
| 0,0,0,1,31,1,67    | 8   |
| 0,0,0,0,26,0,74    | 4   |
| 6,8,10,13,16,21,26 | 4   |
| 1,2,3,10,16,26,42  | 3   |

## Explanation

There is no single best split: every allocation loses to some other one. What wins is beating the allocations people actually chose, so the averages per continent above are the story of the night.

**The best reply to the field.** Knowing all 582 final splits, the best allocation we found is **5, 0, 0, 18, 2, 2, 73**. It beats 470 of them, draws 13 and loses 99, which is 81.87 points, just above the night's top score of 81.50 (5, 0, 0, 20, 1, 1, 73). It comes from a computer search, not a proof: there are about 1.7 billion ways to split 100 soldiers over 7 towers.

Why it works: towers 21, 5 and 1 add up to exactly 27 of the 53 points, a majority. Enough soldiers on those three beats most of the field outright, and the 2 soldiers on towers 8 and 13 pick up those towers from everyone who left them empty. The best plan in the other direction, 7, 1, 1, 17, 34, 36, 4 (win 13, 8, 5 and 1), tops out at 77.92.

**How everyone split their soldiers.** Pick a tower to see exact counts. Every chart runs from 0 to 100 soldiers in steps of 5 (the first bar is exactly 0). The purple "best" bar is where the best split sits.

All rows on one scale. Pick a tower above for the detail.

|        | Tower 1    | Tower 2    | Tower 3    | Tower 5   | Tower 8   | Tower 13   | Tower 21  |
| ------ | ---------- | ---------- | ---------- | --------- | --------- | ---------- | --------- |
| 0      | 219        | 229 (best) | 188 (best) | 101       | 66        | 87         | 54        |
| 1–5    | 291 (best) | 260        | 224        | 171       | 90 (best) | 161 (best) | 65        |
| 6–10   | 56         | 83         | 104        | 72        | 13        | 14         | 17        |
| 11–15  | 10         | 7          | 51         | 105       | 33        | 14         | 8         |
| 16–20  | 0          | 1          | 12         | 80 (best) | 95        | 14         | 8         |
| 21–25  | 0          | 0          | 2          | 40        | 84        | 37         | 13        |
| 26–30  | 0          | 0          | 1          | 7         | 85        | 78         | 14        |
| 31–35  | 0          | 0          | 0          | 0         | 77        | 49         | 15        |
| 36–40  | 1          | 2          | 0          | 3         | 28        | 46         | 21        |
| 41–45  | 2          | 0          | 0          | 2         | 6         | 44         | 35        |
| 46–50  | 0          | 0          | 0          | 1         | 3         | 18         | 29        |
| 51–55  | 0          | 0          | 0          | 0         | 0         | 10         | 41        |
| 56–60  | 0          | 0          | 0          | 0         | 0         | 2          | 41        |
| 61–65  | 0          | 0          | 0          | 0         | 0         | 2          | 62        |
| 66–70  | 0          | 0          | 0          | 0         | 0         | 3          | 46        |
| 71–75  | 0          | 0          | 0          | 0         | 0         | 0          | 65 (best) |
| 76–80  | 0          | 0          | 0          | 0         | 0         | 0          | 21        |
| 81–85  | 0          | 0          | 0          | 0         | 0         | 1          | 8         |
| 86–90  | 0          | 0          | 0          | 0         | 1         | 0          | 1         |
| 91–95  | 0          | 0          | 0          | 0         | 0         | 0          | 4         |
| 96–100 | 3          | 0          | 0          | 0         | 1         | 2          | 14        |

- **Tower 1**: Median 1, average 2.8, 38% put 0. The best split puts **5** here, more than 82% of players did (5% put exactly 5).
- **Tower 2**: Median 1, average 2.4, 39% put 0. The best split leaves this tower empty, like 39% of players.
- **Tower 3**: Median 2, average 3.8, 32% put 0. The best split leaves this tower empty, like 32% of players.
- **Tower 5**: Median 7, average 8.7, 17% put 0. The best split puts **18** here, more than 83% of players did (3% put exactly 18).
- **Tower 8**: Median 20, average 18.6, 11% put 0. The best split puts **2** here, more than 19% of players did (4% put exactly 2).
- **Tower 13**: Median 21, average 19.2, 15% put 0. The best split puts **2** here, more than 29% of players did (8% put exactly 2).
- **Tower 21**: Median 51, average 44.4, 9% put 0. The best split puts **73** here, more than 88% of players did (2% put exactly 73).
