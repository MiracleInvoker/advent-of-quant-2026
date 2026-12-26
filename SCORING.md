# Rules and scoring

## Schedule

One puzzle a day from **1 to 25 December**.

Each puzzle opens at **9 PM IST** and closes at **midnight IST** the same night.

At midnight the answer is revealed and that day is scored.

## Who can play

Every student, from any college.

ISTC participants sign in with **Continue with ISTC**. Everyone else signs in with **Google** and picks their college once.

One account per person.

## Answering

Submit before midnight. After that the day is closed.

You can **change your answer 2 times** (once on betting-pool days). For speed, the time of your **last** change is what counts.

Number answers: plain numbers; commas are ignored. Text answers ignore capitals and extra spaces.

If a question is clarified after it opens, it's marked **Edited** with the time.

## Scoring

Every day is worth up to **100 points**. No answer scores **0**.

Most days are a different game. Each day's question explains its rules and how they give you a **day score**. From **day 13**, your **place** on the day score sets your points:

$$
P = 30 + 70 \cdot \frac{1 - u}{1 + 2u}
$$

where $u$ is the share of the other players ahead of you, from 0 (first) to 1 (last), a tie counting half.

| Rank    | Points |
| ------- | ------ |
| 1st     | 100    |
| Top 10% | 82.5   |
| Top 20% | 70     |
| Top 30% | 60.6   |
| Top 40% | 53.3   |
| Top 50% | 47.5   |
| Top 60% | 42.7   |
| Top 70% | 38.8   |
| Top 80% | 35.4   |
| Top 90% | 32.5   |
| Last    | 30     |

Any answer scores at least **30**, and a day score of 0 (a wrong answer, say) scores exactly 30. Tied players share their place and score the same.

**Example.** 400 people play and 39 finish ahead of you: $u = \tfrac{39}{399} \approx 0.098$, so $P = 30 + 70 \cdot \tfrac{0.902}{1.195} \approx 82.83$.

Days 1 to 12 keep the points they were scored with.

## Bonus rounds

Five extra rounds. Each opens at **9 PM IST** on its first day and closes at **midnight IST** at the end of its last: rounds 1 and 2 run two days (13 to 14 and 15 to 16 Dec), rounds 3 to 5 three days (17 to 19, 20 to 22 and 23 to 25 Dec). Instead of an answer you submit a **Python function** called `strategy` that turns numbers into a number, for example a bid from your private value.

**Check** runs your code in your browser on a few sample inputs. Submit is available once it passes.

Submit as often as you like. The **last version before the close** counts.

Plain Python with math only: no imports, strings, classes, try, lambda or names starting with \_.

Each call gets **50 ms**. An error, a timeout or an invalid value counts as the round's default (usually 0) for that input. If more than 5% of inputs fail, the entry scores 0.

After the close every function is run in an isolated sandbox, and the round is simulated from the saved functions.

Entries are ranked by average payoff, and your place sets your points on the same curve as the daily puzzles (see Scoring): first place 100, last valid entry 30, no valid entry 0.

**Each bonus round's score replaces your worst daily score**, a missed day counting as 0, but only if it's higher. So entering can only help. For example, with days of 80, 0 and 65 and a bonus round of 90, your total is $80 + 90 + 65 = 235$ instead of $145$.

## Leaderboards

**People:** your total points across all days, with each bonus round replacing your worst day if it scored higher.

**Colleges:** ISTC's colleges only, each scored as the total of every player from that college. Players from other colleges still play and appear on the People board.

Equal totals share a place.

## Fair play

Don't share answers before midnight, and don't play on more than one account.

The organisers may remove scores that break these rules.

On anything a question leaves unclear, the organisers' ruling is final.

# Advent of Quant

A new puzzle at 9 PM every day until Christmas, revealed at midnight.

| Points | Rank | Played |
| ------ | ---- | ------ |
| 1826.4 | #29  | 25/25  |

## Bonus rounds

Algorithmic rounds. Each replaces your lowest day.

| B1       | B2       | B3       | B4       | B5       |
| -------- | -------- | -------- | -------- | -------- |
| 99.5 pts | 71.6 pts | 80.8 pts | 76.4 pts | 99.1 pts |

## December

- Day 1, 92.4 points
- Day 2, 78.9 points
- Day 3, 90.9 points
- Day 4, 57.6 points
- Day 5, 94.8 points
- Day 6, 61.9 points
- Day 7, 38.1 points. Replaced by bonus round 4, 76.4 points
- Day 8, 57.3 points
- Day 9, 49.2 points
- Day 10, 78.0 points
- Day 11, 66.6 points
- Day 12, 72.0 points
- Day 13, 36.5 points. Replaced by bonus round 1, 99.5 points
- Day 14, 71.5 points
- Day 15, 37.9 points. Replaced by bonus round 3, 80.8 points
- Day 16, 50.1 points
- Day 17, 86.7 points
- Day 18, 69.7 points
- Day 19, 47.4 points
- Day 20, 58.2 points
- Day 21, 37.8 points. Replaced by bonus round 5, 99.1 points
- Day 22, 43.1 points. Replaced by bonus round 2, 71.6 points
- Day 23, 64.2 points
- Day 24, 85.1 points
- Day 25, 66.5 points
