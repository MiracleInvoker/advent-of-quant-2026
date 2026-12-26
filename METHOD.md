# How the rooms were rebuilt

The site publishes summaries of each round, not every entry. To ask "what if I had played something else?", I needed a room to play it in. So for most writeups I built simulated rooms that agree with everything published, and tested changes there. I modelled them using frontier large language models equipped with code execution.

This page says how that works and how far wrong it can be.

## What doesn't depend on it

- Every score, rank and margin described as real or published.
- Day 3's exact solution and two-chip margins. The plans are published, and every pair of cards is played.
- The code comparisons: lengths, syntax nodes, what each bot does.

## The recipe

1. Fill a room with made-up entries of many styles, plus the real entries that were published.
2. Change one entry at a time, keeping changes that bring the room closer to the published numbers (simulated annealing).
3. Repeat from different random starts, so there are several rooms that all fit.
4. Try the change in every room. If the rooms disagree, there is no answer.

| Round   | Rooms | Fitted to                                                                                             |
| ------- | ----- | ----------------------------------------------------------------------------------------------------- |
| Day 2   | 8     | Counts for every region, averages, common answers, scores of four known plans                         |
| Day 17  | 15    | First heights, median second heights, average scores by height, my score and rank, the winner's score |
| Bonus 1 | 15    | Average bids at six signals, results by bidding style, top three payoffs, median                      |
| Bonus 4 | 8     | Winning numbers, results and picks by style, scores of the top three and mine                         |
| Bonus 5 | 30    | Average, median and the scores of the top three, by weighting 122 known bots                          |

Bonus 2 and 3 use a simpler version: a mix of standard bots weighted to the published style counts. It isn't fitted to any score, so only its direction is worth reading.

## The test: hide a number, then predict it

A room that matches what it was fitted to proves little. So I hid one known score at a time, rebuilt the rooms without it, and checked what they predicted.

| Round   | Hidden score        | Real     | Predicted | Error                                 |
| ------- | ------------------- | -------- | --------- | ------------------------------------- |
| Day 2   | Mine                | 78.9     | 74.1      | 4.8 points too low                    |
| Day 2   | Three other plans   | 78 to 82 | 78 to 80  | within 3 points                       |
| Day 17  | Winner's 2nd flight | 1.05     | 0.96      | 0.09 too low                          |
| Day 17  | My 2nd flight       | 0.89     | 0.80      | 0.09 too low                          |
| Bonus 1 | 1st                 | 0.505    | 0.488     | 0.017 too low                         |
| Bonus 1 | Mine                | 0.503    | 0.519     | 0.016 too high                        |
| Bonus 1 | 3rd                 | 0.500    | 0.478     | 0.022 too low                         |
| Bonus 4 | `return 3`          | 8.5%     | 10.3%     | 1.8 too high, still the best constant |
| Bonus 4 | Mine                | 6.8%     | 7.9%      | 1.1 too high                          |
| Bonus 5 | 1st                 | 3,121    | 3,136     | 15 too high                           |
| Bonus 5 | Mine                | 3,112    | 3,145     | 33 too high                           |
| Bonus 5 | 3rd                 | 3,112    | 3,084     | 28 too low                            |

Three to six rooms per test, thirty for Bonus 5.

## How to read the simulated results

- **Big effects hold up.** Bonus 5's coin prices are worth 80 to 110 canes against an error of about 30. Day 17's duck to 14 finished in the top five in all 39 rooms, including 18 started from different guesses about the players.
- **Small ones don't.** Differences smaller than the errors above are hints. The writeups say so where it matters, mainly the last four bars in Bonus 5 and the floor in Bonus 1.
- **Known results are built in.** When a room is fitted to two scores, the gap between them isn't evidence, because it was put there. That is why the uncertainty in Bonus 1's chart closes to nothing at signal 100, and why Bonus 4 leads with a constant chosen without hindsight.
- **Ranks need care.** I quote a place only when every room agrees on roughly where. On Day 3 they didn't, so there isn't one.

## Running the tests

Each `analysis/` folder has a `hide.py` with its usage at the top (Day 2, Day 17, Bonus 1, Bonus 4 and Bonus 5).
