# Bonus 4, Lowest Unique Gift: how a neural net lost to `return 3`

**39th of 263. My bot won 6.78% of its rounds. The winner won 8.52%, with this:**

```python
def strategy(rnd, hist, u):
    return 3
```

Mine was a neural network with 16 hidden units and 1,208 weights, packed two at a time into seven-digit integers. This is a post-mortem. I retrained that same network in simulated rooms to find out what went wrong, and the answer wasn't quite the one I expected.

## The game

About 15 bots each name a number from 1 to 100, and the lowest number nobody else named wins. You play 20 rounds with the same room and see only how many bots picked each number last round. Then everyone is reshuffled, 500 times over.

With 15 players and a winner in 93% of rounds, an average bot wins 6.2% of the time. Mine was a little better than average.

## Fitting a network into a function with no imports

The sandbox allows plain Python and `math`. The network looks like this:

- **Inputs, 67 of them:** for each number from 1 to 8, how many bots picked it last round (0 to 5 or more). Then the lowest empty number, the lowest number picked exactly once, a constant, the room size, and how many bots went to 12 or above.
- **Hidden layer:** 16 `tanh` units.
- **Output:** a score for each number from 1 to 8, each with its own offset. It plays the highest.

That is 67 × 16 + 16 × 8 + 8 = 1,208 weights. (The packed table has room for 1,216. The last eight are never read.)

The weights are whole numbers from −1,093 to 1,351, which is 2,445 different values. So add 1,093 to make them positive, then write two as one number in base 2,445:

```python
packed = (a + 1093) * 2445 + (b + 1093)      # one literal holds two weights
a, b = packed // 2445 - 1093, packed % 2445 - 1093
```

This looks like a trick for the 8,000-character limit. When I measured it for this writeup, it wasn't:

| Way of storing the weights | Characters | Syntax nodes |
| -------------------------- | ---------- | ------------ |
| Plain signed numbers       | **5,456**  | 2,939        |
| Shifted to be positive     | 7,197      | 1,822        |
| **Packed (submitted)**     | 6,837      | **1,238**    |

Plain numbers are the *shortest* version. What packing saves is syntax nodes, because a negative literal costs three and a packed pair costs one. (Nodes here are everything `ast.walk` visits.) The site refuses functions of 2,000 nodes or more, a limit the problem page never mentions and one I later hit in [Bonus 5](../bonus-5/WRITEUP.md). If you want to carry a model into this sandbox, count nodes, not characters.

It was a neat piece of engineering, and it solved the wrong problem.

## Was it just bad luck?

No. If all 10,000 rounds were independent, luck would move a win rate by about 0.27 points either way. They aren't, because 20 rounds in a row share a room, and in simulation the real figure is 0.30 to 0.35. I finished 1.74 points behind, still nearly four times what luck on both sides explains. (First and second place, 8.52% and 8.09%, are within luck of each other.)

## What went wrong: the network learned its sparring partners

The training pool was mostly clever bots that read the history. That pool is long gone, so I ran the experiment again from scratch. I [fitted simulated rooms](../METHOD.md) of 263 bots to what the page published: the share of rounds won by each number, the average of each playing style, and the results of all three top bots and mine. Then I trained new networks with the same 16 units.

First I trained and tested on the same kinds of history-reading bots. Then I trained on some kinds and tested on a kind the network had never met: bots that chase empty numbers, bots that count crowds, or bots that mix or go against the crowd.

![The same network against familiar and unfamiliar opponents](./img/holdout.png)

| Win rate                                      | 16-unit net | Fixed number that did best in training | `return 3` |
| --------------------------------------------- | ----------- | -------------------------------------- | ---------- |
| Opponents like those it trained on (simulated) | **14.1%**   | 10.9%                                  |            |
| A kind of opponent it had never met (simulated) | 6.2%        | 9.1%                                   | **10.0%**  |
| The real round                                | 6.8%        |                                        | **8.5%**   |

Against familiar bots the network is excellent. Against a new kind it dropped to about what an average bot wins, which is also about what mine did on the night.

The fair rival is the middle column: the constant I would have picked from the same training rooms, with no hindsight. It beat the network in **32 of 45 tests**. `return 3` beat it in all 45, but I chose 3 knowing it had won the real round, and the rooms were fitted to that result. It isn't magic either: it was the best constant in only 3 of the 45.

So "neural nets are too complex for this game" is the wrong lesson. When the simulated room was built from bots it had seen, the same architecture beat every constant. **The model was fine. My guess about who would be in the room was not, and a flexible model turns a wrong guess into a confident wrong move.** A constant can't overfit to an imagined crowd.

Two design flaws made it worse:

- **It chased a signal that everyone else could see.** 179 of the 263 bots read last round's numbers, and most reacted the same way. A number that looked free last round filled up this round. Those 179 bots won 6.16% on average, less than the bots that picked at random (6.38%).
- **It was completely predictable.** After round 1 my function ignores its random input, so the same history always gives the same pick. In a game where matching anyone loses, that is a bad property to have.

## Why 3?

In the site's test rounds, bots picked 3 only 13% of the time, less than any other number from 1 to 5. In the real rounds, 3 took 18% of all wins. A bot that never moves can sit on a quiet number and collect. Mine passed over it: in the same test rounds it picked 3 just 1% of the time.

| Number                          | 1   | 2   | 3       | 4   | 5   | 6 to 10 |
| ------------------------------- | --- | --- | ------- | --- | --- | ------- |
| Picked in the site's test rounds | 17% | 16% | **13%** | 18% | 14% | 20%     |
| Share of real rounds won        | 15% | 18% | **18%** | 12% | 13% | 23%     |

Both rows are published. The test rounds are a small set of made-up situations, so they are a hint about the real rooms and no more. As a check, I hid the winner's score and rebuilt three rooms from everything else on the page. All three still made 3 the best constant, though they overrated it, at 10% against the real 8.5%. So the gap could be seen in the crowd's habits and wasn't only a lucky draw. The page doesn't say how many bots returned 3.

I wouldn't turn this into "always play a constant", though. The 12 bots that stuck to a number other than 1 averaged 6.54%, barely better than random. What won was the *right* constant, and finding it needed only one question: which low number will this room leave alone?

## The test I should have run

Before trusting a trained bot, **hold out whole kinds of opponents, not just random games**, and make it beat every simple rule there. My network fails that second check in the rebuilt rooms: it wins 7.4%, and the constants 2 to 7 average 8.4%. In Bonus 5 I kept 24 unfamiliar bots out of all tuning and tested against 177 naive ones, and [that bot came second](../bonus-5/WRITEUP.md).

## Two smaller versions of the same mistake

I replayed the real submissions from Bonus 2 and 3 against simulated rooms to see which parts of my code mattered.

### Bonus 3, Gift Tag Bluff: 35th of 304, 3.24 against 3.63

I used five hand-set stopping points plus a rule for sudden jumps in the bidding. The winner stopped at `int(55 + 0.45 * x)`. Swapping my steps for that one line, and keeping everything else, recovers the winner's entire lead in simulation (where the gap is wider than the real one, so trust the direction more than the size). The damage was in the lower half: my limit leaps from 64 to 79 between tags 44 and 45, so I stopped too early on one side of the line and paid too much on the other. The jump rule was harmless, worth about +0.02.

### Bonus 2, Snowball Truce: 62nd of 330, 2.73 against 2.82

I built a long state machine that worked out who had broken the truce, and I started throwing one round later than the winners did. The late start looks like the obvious culprit, but it is worth only about 0.004 of the 0.09. Most of the gap comes from opponents who forgive. The top bots test them with a throw and then take advantage. Mine never threw first, and waited for an accidental slip to teach it the same thing.

## When complexity pays

| Round   | What the game asks                                                   | What won                   |
| ------- | -------------------------------------------------------------------- | -------------------------- |
| Bonus 3 | One number: when to stop                                             | One line                   |
| Bonus 4 | Be where a crowd isn't, with one stale clue                          | A constant                 |
| Bonus 2 | Read one opponent through noise                                      | A mid-sized adaptive bot   |
| Bonus 5 | Read one opponent over 100 rounds, with a budget and hidden values   | ~1,900 syntax nodes of modelling |

What separates them is whether you get to **watch the opponent you are playing** for long enough to correct a wrong assumption. In Bonus 5 a bad first guess can be fixed as the game goes on. In Bonus 4 the crowd is reshuffled, the clue is a round old, and whatever you assumed in training is what you play.

## Scripts

[`analysis/packing.py`](./analysis/packing.py) measures the storage options, [`analysis/holdout.py`](./analysis/holdout.py) runs the retraining experiment, and [`analysis/rooms.npz`](./analysis/rooms.npz) holds the eight simulated rooms. The replays are in [`bonus-2/analysis`](../bonus-2/analysis/) and [`bonus-3/analysis`](../bonus-3/analysis/). All simulated rooms are my reconstructions, so trust the direction and rough size of these results, not the last digit.
