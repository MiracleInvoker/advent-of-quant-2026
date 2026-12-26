# Bonus 1, the Maximum Game: second by 0.0020

**2nd of 397, 0.5028 profit an auction against 0.5048.**

Ten players each see a number from 1 to 100. The prize is worth the highest of the ten. The top bid wins and pays itself, and a tie goes to one of the top bidders at random. So a strategy is just a table: for each number I might see, what do I bid?

## The solver

If you can describe the room, the best table can be computed exactly. Let `share[v][b]` be how often a rival has signal `v` and bids `b`, with the whole array adding up to 1:

```python
def best_reply(share):
    F = share.cumsum(0).cumsum(1)          # a rival has signal <= v and bids <= b
    G = F - share.cumsum(0)                # ... and bids strictly below b
    gap = F - G
    win = np.where(gap > 1e-12,            # I win with b, ties split, nobody above v
                   (F**10 - G**10) / (10 * np.maximum(gap, 1e-12)), G**9)
    top = np.diff(win, axis=0, prepend=0)  # ... and the best rival signal is exactly v
    v, b = np.arange(1, 101)[:, None], np.arange(101)
    return [np.argmax((top * (np.maximum(v, x) - b)).sum(0)) for x in range(1, 101)]
```

The part that matters is tracking signal and bid **together**. If I win, nine rivals bid less than me, which says something about their signals, and so about the prize.

It also explains the flat floor in every top table. With a signal of 5 or 50, my own number tells me almost nothing about the highest of ten. All I know is that if I win, the others held back, so I bid the same for both.

## Where the 0.0020 went

I assumed my floor of 73 against the winner's 68 was what cost me first place. It was the other way round. My original solver is gone, so I [rebuilt 15 rooms](../METHOD.md) from the published results and compared the two tables signal by signal:

![Both tables against the best reply, and the running gap to first](./img/floor.png)

- **My higher floor was better.** By signal 82 I was ahead by about 0.0103. I led at that point in all 15 rooms, and in all 9 extra rooms I built with one of the top scores hidden.
- **So I lost it above 82.** They finished ahead, which leaves nowhere else for it to go. About 40% of the swing comes at signals 85 to 89, where I bid 1 or 2 more than they did for the same prizes. About 60% comes at 98 to 100, where they bid 92 and I stopped at 91. Rivals pile up on 91, so that one coin lifts the chance of winning with a 100 from about 70% to 84%.
- **Both floors look too low.** The best floor in these rooms is 77 to 81, and raising mine to 80 would score about 0.519. Treat that as a hint, because rooms rebuilt this way miss a hidden score by 0.01 to 0.02, which is as big as the gain.

That same error is about ten times the gap I'm explaining. The low-signal lead is solid, but the 40/60 split is an estimate.

Luck may explain the gap by itself. Over 2,000,000 auctions it moves each score by about 0.0015. If the two of us drew separate auctions, 0.0020 is about one standard error of the difference. If the site dealt us the same signals it would be less, and the page doesn't say.

To rerun it: [`analysis/fit.py`](./analysis/fit.py) with seeds 1 to 15, then [`analysis/solver.py`](./analysis/solver.py).
