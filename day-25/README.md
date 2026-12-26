# Day 25, 25 Dec — The Present Raid

Set by Madhav

On Christmas night, with Santa's deliveries done, a few grumpy elves creep through town pinching presents from under the trees, and they have to be back in their shed with the loot before sunrise. Each house gives up its presents to the first elf through the door. Whoever comes after finds an empty tree.

**The town.** The town is a **12** by **12** grid with **78** houses. Each holds between **1** and **5** presents, shown on the map, and the houses far from the shed hold the most. The pine trees and the frozen pond can't be crossed.

**Your route.** Start on any square of the town, then draw a route of up to **32** steps that ends on one of the **4** squares of the shed in the middle. Each step goes to a square next to the last one, up, down, left or right, and your route can't visit a square twice: the owners will be waiting for you the second time. You reach your start at step 0 and each next square one step later, and you take a house's presents just by reaching it. A route that isn't back in the shed by step 32 doesn't count.

**The races.** At midnight Santa races every possible group of **3** elves, each elf running their own route. In a race, a house's presents go to the elf in the group who reached it at the earliest step. Elves who reach it at the same step share them equally. Nobody sees anyone else's route until midnight.

**Your presents.** Your score is the number of presents you steal per race, averaged over every group of 3 you are in.

### Example

Your route passes 25 houses holding 80 presents. In one race, one of the other two elves starts on a 5-present house that you reach at step 9, so those 5 are theirs. The same elf reaches a 4-present house at step 3, the same step as you, so you share it. The third elf never crosses your route. You steal $80 - 5 - 2 = 73$ presents in that race.

"Elves" means everyone who submitted today. You can change your answer twice before midnight.

## Scoring

**Advent score.** You place by the presents you steal per race, and your place sets your points on the points curve.

**Points curve**

$P = 30 + 70 \cdot \dfrac{1 - u}{1 + 2u}$, where $u$ is the share ahead of you

| Rank    | Points  |
| ------- | ------- |
| 1st     | 100     |
| Top 10% | 82.5    |
| Top 20% | 70      |
| You     | 66.46   |
| Top 30% | 60.625  |
| Top 40% | 53.3333 |
| Top 50% | 47.5    |
| Top 60% | 42.7273 |
| Top 70% | 38.75   |
| Top 80% | 35.3846 |
| Top 90% | 32.5    |
| Last    | 30      |

---

| Presents per race | Place       | Points |
| ----------------- | ----------- | ------ |
| 61.75             | 66th of 278 | +66.5  |

## Results

| Answers | Most presents per race | Median | Elves per square | Busiest start |
| ------- | ---------------------- | ------ | ---------------- | ------------- |
| 278     | 65.15                  | 57.91  | 1 to 166         | L3, 25 elves  |

Redder squares had more elves through them. Your route is numbered by step, with your share of each house as a bar under it; the dashed gold line is the winning route, L2 then WWNWWWSSWWNWNWSWWSSSSEESSSENEEEN.

**Village map, 12 by 12, your route has 32 steps**

|     | A   | B    | C    | D    | E    | F    | G    | H    | I   | J    | K    | L   |
| --- | --- | ---- | ---- | ---- | ---- | ---- | ---- | ---- | --- | ---- | ---- | --- |
| 1   |     | 5    | 5    | 4    |      |      | 3    | 3    | 5   | 5    |      |     |
| 2   | 4   |      | 4    |      | 3    | Pine | 3    | 2    |     | 4    | 4    | 4   |
| 3   | 5   | 3    | Pine |      | 3    | 2    | 2    | 3    | 2   |      | Pine | 5   |
| 4   | 4   |      |      | 3    | 1    |      | 1    | 1    | 3   | 3    |      | 3   |
| 5   | 4   |      | 2    | 1    | Pond | Pond |      | 2    |     | 3    |      |     |
| 6   | 3   | 2    | 3    |      | Pond | Shed | Shed |      |     |      |      | 3   |
| 7   | 2   | 2    | 3    |      | 1    | Shed | Shed | 1    | 2   | Pine | 3    |     |
| 8   | 4   | Pine |      | 2    |      | 1    | 2    |      | 2   | 2    | 3    |     |
| 9   |     | 4    | 3    | 2    |      |      | 3    |      | 4   | Pond | Pond | 4   |
| 10  | 5   | 4    | 3    | Pine | 3    |      | 3    |      | 4   | Pond | 4    |     |
| 11  |     |      | 3    |      | 2    |      |      | Pine | 5   |      |      | 5   |
| 12  |     | 5    | 5    | 4    |      | 3    |      | 4    | 5   |      |      | 5   |

| Houses | Presents | Pine  | Pond | Shed | The winning route |
| ------ | -------- | ----- | ---- | ---- | ----------------- |
| Red    | Gold     | Green | Blue | Gold | Dashed gold line  |

**Your route, numbered by step**

|     | A   | B    | C    | D    | E    | F    | G    | H    | I   | J    | K    | L   |
| --- | --- | ---- | ---- | ---- | ---- | ---- | ---- | ---- | --- | ---- | ---- | --- |
| 1   |     |      |      |      |      |      | 5    | 4    | 3   | 2    |      |     |
| 2   |     |      |      |      |      | Pine | 6    | 7    |     | 1    | 0    |     |
| 3   |     |      | Pine |      | 11   | 10   | 9    | 8    |     |      | Pine |     |
| 4   |     |      |      | 13   | 12   |      |      |      |     |      |      |     |
| 5   |     |      | 15   | 14   | Pond | Pond |      |      |     |      |      |     |
| 6   |     | 17   | 16   |      | Pond | Shed | Shed |      |     |      |      |     |
| 7   |     | 18   | 19   | 20   | 31   | 32   | Shed |      |     | Pine |      |     |
| 8   |     | Pine |      | 21   | 30   | 29   | 28   |      |     |      |      |     |
| 9   |     |      |      | 22   | 23   |      | 27   |      |     | Pond | Pond |     |
| 10  |     |      |      | Pine | 24   | 25   | 26   |      |     | Pond |      |     |
| 11  |     |      |      |      |      |      |      | Pine |     |      |      |     |
| 12  |     |      |      |      |      |      |      |      |     |      |      |     |

| Your route | Square | Your share of each house |
| ---------- | ------ | ------------------------ |
| 0          | K2     | 99%                      |
| 1          | J2     | 94%                      |
| 2          | J1     | 79%                      |
| 3          | I1     | 77%                      |
| 4          | H1     | 85%                      |
| 5          | G1     | 89%                      |
| 6          | G2     | 89%                      |
| 7          | H2     | 91%                      |
| 8          | H3     | 90%                      |
| 9          | G3     | 85%                      |
| 10         | F3     | 89%                      |
| 11         | E3     | 86%                      |
| 12         | E4     | 93%                      |
| 13         | D4     | 89%                      |
| 14         | D5     | 87%                      |
| 15         | C5     | 86%                      |
| 16         | C6     | 81%                      |
| 17         | B6     | 82%                      |
| 18         | B7     | 80%                      |
| 19         | C7     | 81%                      |
| 20         | D7     |                          |
| 21         | D8     | 94%                      |
| 22         | D9     | 88%                      |
| 23         | E9     |                          |
| 24         | E10    | 84%                      |
| 25         | F10    |                          |
| 26         | G10    | 71%                      |
| 27         | G9     | 68%                      |
| 28         | G8     | 78%                      |
| 29         | F8     | 89%                      |
| 30         | E8     |                          |
| 31         | E7     | 75%                      |
| 32         | F7     |                          |

**The winning route**

|     | A   | B    | C    | D    | E    | F    | G    | H    | I   | J    | K    | L   |
| --- | --- | ---- | ---- | ---- | ---- | ---- | ---- | ---- | --- | ---- | ---- | --- |
| 1   |     |      | 14   | 13   |      |      | 6    | 5    | 4   | 3    |      |     |
| 2   | 17  | 16   | 15   | 12   | 11   | Pine | 7    |      |     | 2    | 1    | 0   |
| 3   | 18  |      | Pine |      | 10   | 9    | 8    |      |     |      | Pine |     |
| 4   | 19  |      |      |      |      |      |      |      |     |      |      |     |
| 5   | 20  |      |      |      | Pond | Pond |      |      |     |      |      |     |
| 6   | 21  | 22   | 23   |      | Pond | Shed | Shed |      |     |      |      |     |
| 7   |     |      | 24   |      |      | Shed | 32   |      |     | Pine |      |     |
| 8   |     | Pine | 25   | 28   | 29   | 30   | 31   |      |     |      |      |     |
| 9   |     |      | 26   | 27   |      |      |      |      |     | Pond | Pond |     |
| 10  |     |      |      | Pine |      |      |      |      |     | Pond |      |     |
| 11  |     |      |      |      |      |      |      | Pine |     |      |      |     |
| 12  |     |      |      |      |      |      |      |      |     |      |      |     |

**Elves through each square**

|     | A   | B    | C    | D    | E    | F    | G   | H    | I   | J    | K    | L   |
| --- | --- | ---- | ---- | ---- | ---- | ---- | --- | ---- | --- | ---- | ---- | --- |
| 1   | 42  | 69   | 70   | 48   | 25   | 11   | 111 | 125  | 130 | 128  | 1    | 1   |
| 2   | 82  | 34   | 22   | 22   | 34   | Pine | 108 | 83   | 11  | 127  | 118  | 116 |
| 3   | 118 | 15   | Pine | 2    | 100  | 98   | 123 | 124  | 89  | 7    | Pine | 109 |
| 4   | 122 | 2    | 2    | 73   | 73   | 9    | 54  | 76   | 104 | 91   | 25   | 86  |
| 5   | 126 | 3    | 71   | 73   | Pond | Pond | 38  | 72   | 46  | 67   | 8    | 58  |
| 6   | 130 | 70   | 94   | 6    | Pond | 5    | 57  | 44   | 20  | 25   | 55   | 58  |
| 7   | 115 | 64   | 89   | 69   | 60   | 120  | 121 | 94   | 82  | Pine | 76   | 30  |
| 8   | 96  | Pine | 20   | 56   | 38   | 89   | 120 | 39   | 150 | 91   | 103  | 45  |
| 9   | 100 | 105  | 117  | 61   | 39   | 14   | 112 | 50   | 150 | Pond | Pond | 44  |
| 10  | 107 | 120  | 115  | Pine | 44   | 42   | 87  | 34   | 166 | Pond | 26   | 45  |
| 11  | 4   | 42   | 116  | 6    | 18   | 4    | 12  | Pine | 160 | 1    | 26   | 46  |
| 12  | 3   | 58   | 126  | 113  | 107  | 97   | 105 | 112  | 165 | 45   | 45   | 46  |

| Presents per race | Elves |
| ----------------- | ----- |
| Under 30          | 5     |
| 30 to 40          | 2     |
| 40 to 50          | 14    |
| 50 to 60          | 164   |
| 60 to 70          | 92    |
| 70 or more        | 0     |

| Route length   | Elves | Presents per race, average |
| -------------- | ----- | -------------------------- |
| Under 28 steps | 9     | 23.75                      |
| 28 to 31       | 35    | 56.65                      |
| All 32         | 233   | 57.63                      |
