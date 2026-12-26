# Day 20, 20 Dec — The Frozen Chessboard

Set by Sanjith and Madhav

Mrs. Claus has frozen the workshop pond into a chessboard. Every elf stands on one square as a snow queen. The fewer elves who can see you, the better, and elves on your own square count three times over.

**Your square.** Tap a square on the board. Dark squares are blocked.

**Your queen's sight.** From your square, your queen looks along all 8 lines, like a chess queen. A line stops at the edge of the board or at a blocked square, which it doesn't see. Every free square a line reaches is in sight.

**Crowding.** $E$ is the number of other elves on your square, and $N$ the number of other elves on squares your queen sees. Your crowd is $3E + N$, and your score is

$$
\text{score} = \frac{100}{\text{crowd}}.
$$

**Early elves.** Your score counts **1.5x** if you answer at 9 PM, falling steadily to **1x** at midnight. Only the time of your last change counts.

**The live board.** Every elf's square is on the board for everyone to see, as it stands right now. Changes show up too.

### Example

Say you pick a3. Your queen sees b3 and c3 along the row (stopped by d3), a2 and a1 below (a4 above is blocked), b4 up the diagonal (stopped by c5), and b2 and c1 down the other. That's **7** squares.

Three other elves are on a3 and 10 more stand on those 7 squares, so your crowd is $3 \times 3 + 10 = 19$ and your score is $100/19 \approx 5.26$. If your last change was at 10:30 PM, it counts 1.25x, so you score about 6.58.

## Scoring

**Advent score.** You place by your score, bonus included, and your place sets your points on the points curve.

**Points curve**

$P = 30 + 70 \cdot \dfrac{1 - u}{1 + 2u}$, where $u$ is the share ahead of you

| Rank    | Points  |
| ------- | ------- |
| 1st     | 100     |
| Top 10% | 82.5    |
| Top 20% | 70      |
| Top 30% | 60.625  |
| You     | 58.23   |
| Top 40% | 53.3333 |
| Top 50% | 47.5    |
| Top 60% | 42.7273 |
| Top 70% | 38.75   |
| Top 80% | 35.3846 |
| Top 90% | 32.5    |
| Last    | 30      |

---

| Score | Place        | Points |
| ----- | ------------ | ------ |
| 1.96  | 109th of 328 | +58.2  |

You stood on b6. 8 other elfves shared it and 48 stood in your queen's sight, a crowd of 72, so you scored 100/72, counted 1.41x. Ahead of 219, level with 0, behind 108.

## Results

| Answers | Best | Median |
| ------- | ---- | ------ |
| 328     | 2.2  | 1.9    |

At midnight the best square to join was g6, with a crowd of 71. Answers counted 1.37x on average.

|     | a       | b     | c       | d       | e       | f   | g       | h       |
| --- | ------- | ----- | ------- | ------- | ------- | --- | ------- | ------- |
| 8   | 20      | 3     | blocked | 0       | 1       | 6   | 4       | 19      |
| 7   | 2       | 1     | 6       | 4       | 17      | 0   | 1       | blocked |
| 6   | 9       | **9** | blocked | 0       | 1       | 1   | 19      | blocked |
| 5   | 3       | 12    | blocked | 20      | 0       | 1   | blocked | 4       |
| 4   | blocked | 0     | 1       | 2       | 1       | 2   | 7       | 10      |
| 3   | 22      | 0     | 1       | blocked | 2       | 1   | 12      | 8       |
| 2   | 1       | 4     | 13      | 14      | 1       | 0   | blocked | 4       |
| 1   | 4       | 8     | 2       | 7       | blocked | 14  | 16      | 8       |

Elves on each square at midnight, yours marked in gold.

| Most picked | Elves | Crowd each |
| ----------- | ----- | ---------- |
| a3          | 22    | 75         |
| d5          | 20    | 73         |
| a8          | 20    | 75         |
| g6          | 19    | 68         |
| h8          | 19    | 78         |
| e7          | 17    | 75         |
| g1          | 16    | 75         |
| f1          | 14    | 75         |

| Last answer    | Elves | Average score |
| -------------- | ----- | ------------- |
| 9:00 to 9:30   | 182   | 1.96          |
| 9:30 to 10:00  | 45    | 1.84          |
| 10:00 to 10:30 | 43    | 1.73          |
| 10:30 to 11:00 | 18    | 1.58          |
| 11:00 to 11:30 | 18    | 1.43          |
| 11:30 to 12:00 | 22    | 1.33          |
