# Bonus 5, Santa's Wrapped Boxes: second place, and what decided it

**2nd of 243. 3,112.226 candy canes a game, against 3,121.377 for first and 3,112.214 for third. The middle bot made 2,677.**

This was the one bonus round where a long, complicated bot was the right answer. All three top entries were close to the site's size limit, and all three do the same job: work out how the opponent bids, then pay just enough to win the boxes worth winning.

Below is how mine works, which parts earned their place, and where the 9.15 canes to first went. The short answer to the last one is mostly luck, plus one real weakness.

## The game

100 wrapped boxes hold 1 to 100 candy canes, in random order. Two players have 2,525 coins each. Every round both bid in secret, and the higher bid pays and takes the box. Ties lose the box. **Whoever won the last box peeks into the next one.** You see every bid, but only the contents of the boxes you open. You play everyone, and total canes decide the ranking.

Three things follow:

- **It is a duel over 100 rounds,** so there is time to learn how this opponent bids.
- **Coins are only worth what they can still buy.** Overpaying by 5 now costs you a later box.
- **When they peek and you don't, winning is bad news.** If you outbid them, the box is probably a poor one.

## How the bot thinks

Each turn it replays the whole game from the bid history, because functions can't store anything. Then it scores every sensible bid and plays the best:

```
worth of bid b = chance it wins × (box value + peek value − lam × b)
               + mu × what they are expected to pay if I lose
```

The rest is about filling in those numbers.

### 1. What will they bid? Six references, one winner

The bot sorts their past bids into two piles: those made blind and those made after peeking. A bid of 30 means very different things in each.

Then it asks what their bids are tied to. There are six candidates:

1. their coins per box left
2. nothing (they bid flat amounts)
3. my coins per box left
4. my last bid
5. my average over the last 10 rounds
6. my recent average in whichever situation matters to them

For each one, it rescales all their past bids to today and measures how much they scatter. The steadiest explanation wins, and the rescaled bids become the forecast. The five that aren't their own budget must be about four times steadier to be chosen, since with six explanations to try, one will always look good by accident. If the forecast is still scattered, the bot adds 1 or 2 coins of safety margin.

### 2. What is a coin worth? Two shadow prices

`lam` is how many canes one of my coins could still win later. `mu` is what I gain when they spend one of theirs. With `rho` as my coins divided by theirs, per box left, and `s` as their coins per box:

```
lam = 17.0 × rho^−0.75 × (average box left / 50.5) / s
mu  = 11.5 × rho^−0.40 × (average box left / 50.5) / s
```

At the start, `lam` is about 0.67 canes a coin and `mu` about 0.46. If I'm richer, my coins are worth less, so I bid more freely. If I'm poorer, I get picky. If good boxes are still out there, both go up. (There is also a cap for when I'm far ahead.) Because `mu` is positive, losing to a high bid isn't a total loss: they paid for it.

### 3. What is a box worth when only they can see it?

If I win with a bid that beats the lower 40% of their peeking bids, I should expect a box from the lower 40%. So its value isn't the average box, but the average box times my chance of winning. (That is exact while the boxes left are spread evenly from low to high, and rougher late in the game.) That one term stops the bot from proudly collecting the boxes everyone else turned down.

**The `looseness` check** tests whether that logic applies. It compares each box I took while they were peeking with how high they had bid for it. If higher bids didn't mean better boxes, they are ignoring their peek or faking it. The bot then moves back towards valuing the box as average.

### 4. What is the next peek worth?

Winning also buys the next peek. The bot estimates it as my expected result when I peek minus my expected result when they do, starting from a guess of 20 canes and trusting its own estimate more as evidence builds.

### 5. Is the opponent learning from me?

Many strong bots do what mine does: watch bids and play the best reply. So mine carries a small copy of such a bot. It asks, "if they were learning from my bids, what would they have done in the last few rounds?" If the copy's answers land within 2.5 coins of what they really did, its next prediction joins the forecast, with weight 10 × (hit rate)². One hit in four gives it a bit over a third of the say. Four in four gives it over 90%. It is only consulted when the ordinary forecast is shaky.

### 6. Two small corrections

- **Boxes I've opened.** The average box left is worked out from what I have seen, instead of assuming 50.5.
- **The copier discount.** If their bids seem to follow mine, every coin I bid makes later boxes dearer, win or lose. So the bot charges itself 20% extra per coin.

### 7. When rich, just win

Once I have at least 60% as many coins *per box* as they have *in total*, with two or more boxes left, it stops modelling. It bids their whole purse plus one and skips only the smallest boxes.

## Which parts mattered

I [rebuilt 30 rooms](../METHOD.md) that match the page's published results, then removed one part at a time. These rooms miss a hidden bot's score by 15 to 33 canes, so trust the big bars and not the small ones.

![What each part of the bot was worth](./img/ablation.png)

- **The prices were the biggest part.** Ignoring who is richer costs 114 canes a game, and a fixed coin price costs 103. Giving no value to the rival's spending costs 81.
- **Prediction came next.** Allowing only one reference costs 69 to 79. Dropping the learner model costs 61.
- **The last four are too small to call.** Peek value, `looseness`, opened boxes and the copier discount each land within about 5 canes of zero, and their room ranges reach it. The copier discount may even have hurt.
- **Together those four do matter.** Removing all of them at once costs about 13 canes (8 to 22). Each one seems to cover for the others, which testing one part at a time can't show.

`looseness` was insurance. In testing it gained about 28 canes a game against 20 unusual opponents I wrote for it, and over 150 against some that fake their peek. The rebuilt rooms have few of those.

## Where did the 9.15 canes go?

**Mostly luck.** Each pair plays only two games. In my replays, luck alone moves my average by about 6 canes and the winner's by about 10, so a 9-cane gap between us is no more than chance would produce. Replaying the round in the 30 rooms, my bot finishes ahead of the winner's 58% of the time. Read that as a coin flip and nothing more. The rebuilt rooms still pay both of us 20 to 30 canes more than the real one did, so they are probably a little short of strong bots, and strong bots are where the winner does better. Second and third, 0.012 canes apart, were a coin flip that I won.

**But I lose to both of them face to face.** Over 6,000 simulated games per pair:

| Match          | Average canes   | First bot wins |
| -------------- | --------------- | -------------- |
| Mine v 1st     | 2,387 v 2,575   | 26%            |
| Mine v 3rd     | 2,362 v 2,565   | 18%            |
| 1st v 3rd      | 2,521 v 2,448   | 64%            |

Each is one opponent out of 242, so losing to the winner costs me only about 0.8 canes a game. It still points to the real weakness, which shows up against the strongest bots in general:

| Opponents (simulated)                | Mine      | 1st       | 3rd       |
| ------------------------------------ | --------- | --------- | --------- |
| Six strongest LLM rivals             | 2,573     | **2,597** | 2,501     |
| Other LLM rivals                     | **3,704** | 3,628     | 3,672     |
| Simple rules                         | 3,812     | 3,821     | **3,822** |
| Bots that copy or outbid you by one  | 4,468     | 4,495     | **4,500** |
| Random bidders                       | **2,751** | 2,727     | 2,696     |
| Unusual rules                        | 3,633     | 3,618     | **3,704** |

**Why does 3rd beat me so easily and still do worse than me against the strongest rivals?** I replayed 120 games of each pairing to see. Against me, 3rd wins the same number of boxes (49 each) at almost the same price (50.7 coins against my 50.1). But its boxes hold 52.3 canes on average and mine hold 48.1. It isn't outbidding me, it is leaving me the worse boxes. The strongest rivals don't let that happen: their boxes against 3rd average 49.6. The winner does the same thing to me, on a smaller scale (51.3 against 49.4). So my leak is in choosing *which* boxes to win.

Three good bots with three different profiles, and nearly the same total. A room with more top-level bots suits the winner. A room with more middling ones suits me.

## What the other two did better

|                     | Mine                                            | 1st                                                                    | 3rd                                                         |
| ------------------- | ----------------------------------------------- | ---------------------------------------------------------------------- | ----------------------------------------------------------- |
| **Coin price**      | Fixed formula from both purses                  | Shooting method: plays the rest of the game forward six times, nudging the price by smaller and smaller steps until its coins run out on time | Tuned formula, with different settings by type of opponent |
| **Prediction**      | Picks the best of 6 references                  | Similar, plus a search for an exact rule behind all their recent bids  | Blends 42 predictors, weighted by how well each has done    |
| **Unreadable rival** | Adds a safety margin                            | Falls back to a simple schedule                                        | Falls back to a mixed schedule that is hard to read         |
| **Rivals who read me** | Copy of a learning bot                       | Detects anyone bidding just above its average                          | Several predictors that follow its own bids                 |
| **Opening bid**     | 35                                              | 44                                                                     | 33                                                          |

Two of these are worth stealing:

1. **Solve for the coin price instead of guessing its shape.** My exponents were tuned against my own practice pool. The winner's bot works out, each turn, the price at which its budget lasts exactly to the end. That adapts to an opponent I never imagined.
2. **Have a plan for when prediction fails.** Both rivals notice when they can't read the opponent and switch to a schedule. Mine keeps trusting its best guess with a coin or two of margin, which is exactly what a strong learner punishes.

The winner also opens at 44. Changing only my opening bid from 35 to 44 costs me 13 canes in simulation, so the number only works inside their design.

**What I'd try next:** the winner's price solver, about 420 syntax nodes including the forward play. Fitting it in means giving up my fixed formulas and the peek estimate, and still finding about 150 nodes elsewhere. I haven't built it, so whether it helps my forecasts is open.

## How it was built

I modelled the room using frontier large language models equipped with code execution. 18 LLM rivals stood in for the strong part of the field, next to about 80 short rules for everyone else. Three habits mattered more than any formula:

- **Enough games to beat the noise.** One outside review of the bot claimed gains of up to 150 canes, from tests of 12 to 15 games. Luck alone moves a result that small by about 70. Over 2,000 games on the same boxes, most of the gains vanished and some turned negative.
- **Opponents kept out of tuning.** 24 unusual bots were used only for checking, and I ran a room of 177 naive bots on top. That was the lesson from [Bonus 4](../bonus-4/WRITEUP.md), where I never tested my neural net against a room of simple bots.
- **Knowing the size limit.** The page lists 8,000 characters, but the checker also says "Keep it under 2000 syntax nodes." My version was refused on the last evening at 2,258 nodes and had to be cut to 1,899. Rewriting the same logic more tightly cost about 1 cane. Deleting the four small features would have saved about as many nodes (365) and cost about 13. I count with `sum(1 for _ in ast.walk(ast.parse(code)))`. By that count the top three entries have 1,991, 1,899 and 1,984, so all of us were squeezed by the same limit.

My forecasts still ran high. The practice rooms said 3,250 to 3,820 canes, and the real round paid 3,112, because the field was stronger than nearly every room I had built.

## Why complexity paid here

The page sorts entries by style. Bots that only read their peek averaged 1,973, and the best of them made 2,820. Bots that react to the other player's bids averaged 2,604, and the best made 3,121. A fixed rule gets read, then beaten by one coin, a hundred times in a row.

In Bonus 4 the crowd was reshuffled before you could learn anything about it, and a constant won. Here you watch one opponent for 100 rounds, so a wrong first guess gets corrected. That is when a model is worth its size.

## Running the analysis

[`analysis/ablation.py`](./analysis/ablation.py) prints the ablation, the opponent table and the replayed gap from saved results. [`analysis/duel.py`](./analysis/duel.py) replays the three-way matches. The LLM rivals' code isn't included, so a fresh run of [`analysis/play.py`](./analysis/play.py) uses only the hand-written ones and gives different numbers. The rooms are my reconstructions: they match the published averages, but they are not the real entries.
