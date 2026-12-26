# Day 9, 9 Dec — The Reindeer Derby

Set by Shashwat

Five reindeer race tonight to lead Santa's sleigh. The elves have timed them all year, so the win chances are known exactly:

| Rudolph | Comet  | Vixen  | Cupid | Blitzen |
| ------- | ------ | ------ | ----- | ------- |
| 35.05%  | 25.41% | 18.87% | 9.55% | 11.12%  |

**Place your bet:**
You get **100 chocolate chips**. Split all of them across the reindeer however you like. All chips go into one **Pot**. Whoever backed the winner shares the whole Pot, in proportion to their chips.

So your payout depends on what everyone else does. If you hold 1% of all the chips on Comet and Comet wins, you get 1% of the Pot.

**Early chips count extra.** A chip placed at 21:00 counts as 1.05 chips, and the bonus shrinks steadily to 1.00 at midnight.

**The board.** Live pools and payouts are shown until 23:30, then the board freezes. You can still bet until midnight. You can change your bet **once**. Your new chips get the bonus for the time you change it.

**Scoring.** The race runs at midnight just for fun. Your score doesn't depend on who wins. You're paid your expected winnings:

$$
\text{Profit} = \sum_{\text{reindeer}} \text{win chance} \times \text{your payout if it wins} \;-\; 100
$$

## Scoring

**Your Advent score** works on your profit:

$$
\text{Advent score} = 100 \times \frac{\text{players you beat} + \tfrac{1}{2} \times \text{players you tie}}{\text{players} - 1}
$$

Day 9 was scored this way, before the points curve. From day 13, your place sets your points.

---

| Profit | Place        | Points |
| ------ | ------------ | ------ |
| +4.25  | 219th of 430 | +49.2  |

Your chips counted 1.036x. Ahead of 211, level with 0, behind 218.

## Results

| Answers | Best profit | Median profit |
| ------- | ----------- | ------------- |
| 430     | +6.03       | +4.27         |

🏁 Blitzen won the race. For fun only: you'd have been paid 0 chips.

| Reindeer | Rudolph | Comet  | Vixen  | Cupid  | 🏁 Winner: Blitzen |
| -------- | ------- | ------ | ------ | ------ | ------------------ |
| Chance   | 35.05%  | 25.41% | 18.87% | 9.55%  | 11.12%             |
| Pool     | 15,549  | 11,241 | 8,603  | 4,207  | 4,935              |
| Pays     | 2.86x   | 3.96x  | 5.18x  | 10.59x | 9.02x              |
| Worth    | 1.00    | 1.01   | 0.98   | 1.01   | 1.00               |
| You      | 0       | 100    | 0      | 0      | 0                  |

Pot 44,535 chips from 430 players.

**Best bet sent**

Cupid 100

+6.03, sent by 2

**Best possible at midnight against this room**

Rudolph 30, Comet 38, Cupid 23, Blitzen 9

+0.55

### Average profit by when the bet was placed

|             |       |     |
| ----------- | ----- | --- |
| 21:00-22:00 | +4.53 | 291 |
| 22:00-23:00 | +2.61 | 62  |
| 23:00-23:30 | +1.16 | 30  |
| 23:30-00:00 | +0.42 | 47  |

### Most common answers

|                |     |
| -------------- | --- |
| 35,25,19,10,11 | 72  |
| 100,0,0,0,0    | 22  |
| 20,20,20,20,20 | 15  |
| 0,0,100,0,0    | 13  |
| 0,100,0,0,0    | 10  |
