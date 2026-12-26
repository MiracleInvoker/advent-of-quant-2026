# Day 23, 23 Dec — The Snowball Fight

Set by Nirav

Behind the workshop, the elves settle the year's arguments with snow. Nobody has time to watch, so each elf writes their whole fight down before it starts, and tonight every plan fights every other plan. Ducking keeps you safe, but you only get to duck **3** times.

**Your plan.** For each of the **8** turns, pick one move:

- **Make** a snowball. You can stockpile them.
- **Throw** a snowball. You must be holding one.
- **Duck.** At most **3** times in the whole fight.

You start with no snowballs.

**A fight.** Both elves move at the same time. Throw while the other elf is making a snowball and you hit them: you win, and the fight ends. A throw at an elf who ducks misses. If you both throw, the snowballs collide. Either way, the snowballs thrown are gone. If nobody is hit after 8 turns, the fight is a draw.

### Example

| Turn  | 1    | 2     | 3     |
| ----- | ---- | ----- | ----- |
| You   | Make | Duck  | Throw |
| Rival | Make | Throw | Make  |

You duck their throw on turn 2. On turn 3 they're out of snowballs and making another, so you hit them and win. Had you made a snowball on turn 2 instead, their throw would have hit you and they would have won.

**Everyone against everyone.** At midnight your plan fights every other elf's plan once. Your win rate is the share of those fights you win, counting a draw as half.

"Elves" means everyone who submitted today. You can change your answer twice before midnight.

## Scoring

**Advent score.** You place by your win rate, and your place sets your points on the points curve.

**Points curve**

$P = 30 + 70 \cdot \dfrac{1 - u}{1 + 2u}$, where $u$ is the share ahead of you

| Rank    | Points  |
| ------- | ------- |
| 1st     | 100     |
| Top 10% | 82.5    |
| Top 20% | 70      |
| You     | 64.18   |
| Top 30% | 60.625  |
| Top 40% | 53.3333 |
| Top 50% | 47.5    |
| Top 60% | 42.7273 |
| Top 70% | 38.75   |
| Top 80% | 35.3846 |
| Top 90% | 32.5    |
| Last    | 30      |

---

| Win rate | Place       | Points |
| -------- | ----------- | ------ |
| 61.33%   | 56th of 310 | +64.2  |

MDDTMDTM won 144, drew 91, lost 74.

## Results

| Answers | Best | Median | Different plans |
| ------- | ---- | ------ | --------------- |
| 310     | 72%  | 46.3%  | 83              |

The best plan to bring tonight was MMDTTMDT winning 71.9%.

| Most common | Elves | Win rate |
| ----------- | ----- | -------- |
| MDDTMDTM    | 51    | 61.3%    |
| MDDTMTMT    | 35    | 46.3%    |
| MDTMDTMT    | 24    | 38.4%    |
| MMDTTMDT    | 14    | 72%      |
| MDTMTMDT    | 13    | 35.9%    |

| Best win rates | Elves | Win rate |
| -------------- | ----- | -------- |
| MMDTTMDT       | 14    | 72%      |
| MMDDTTMT       | 4     | 71.4%    |
| MMDTTMTD       | 9     | 71.2%    |
| MMDTTDMT       | 4     | 67.6%    |
| MTMDTMDT       | 3     | 66.5%    |

**When fights ended**

Share of fights decided on each turn, and draws

| 1   | 2    | 3    | 4     | 5     | 6    | 7     | 8    | Draw |
| --- | ---- | ---- | ----- | ----- | ---- | ----- | ---- | ---- |
| 0%  | 6.2% | 6.9% | 24.5% | 18.5% | 6.7% | 11.8% | 5.4% | 20%  |

| Snowballs made | Elves | Average win rate |
| -------------- | ----- | ---------------- |
| 3              | 300   | 50.5%            |
| 4              | 10    | 34.9%            |
| 5              | 0     | —                |
| 6 or more      | 0     | —                |
