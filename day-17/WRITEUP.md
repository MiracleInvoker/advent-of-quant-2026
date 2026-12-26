# Day 17, Reindeer Fly-Off: one number, about 20 places

**26th of 346, 1.70 points out of 4, against 1.89 for first.** You pick a height, and if you fly above a hidden fog line you score nothing. Of the reindeer still flying, the highest scores 2 and the next 1. Then the same three fly again under the same fog, and all you hear first is whether you were lowest, middle or highest.

|        | First | After lowest | After middle | After highest |
| ------ | ----- | ------------ | ------------ | ------------- |
| Mine   | 53    | 6            | 8            | **51**        |
| Winner | 56    | 11           | 12           | **14**        |

I flew 53 and usually heard "highest" (69% of the time). It is tempting to read that as good news and stay put. But the signal compares heights only, so it says **nothing about the fog**. What it does say is that both rivals flew lower, and that they now know they weren't highest.

What matters now is what those two do next. In 15 rooms [rebuilt from the published results](../METHOD.md), after I hear "highest":

- someone climbs above 51 in 42% of flights, so staying there often isn't even the highest
- about a third of rivals drop to 14 or lower, leaving room just above them

![Total score for each possible second height after "highest"](./img/second-height.png)

Staying at 51 earns 0.82 points in the second flight. Dropping to 14 earns about 1.02, because 14 clears the fog 87% of the time, beats everyone who dived lower, and wins whenever those who stayed high get lost.

**Changing that single 51 to 14 takes me from 26th into the top five.** That held in all 39 rooms I tried, including 18 that started from quite different guesses about how people play, and 6 where the winner's score was hidden from the fit. The size is less certain than the direction: the gain runs from 0.06 to 0.17 points.

**Why I didn't see it.** Look at the shape of the curve. 51 sits on a small hill of its own: 50 is the best height anywhere nearby, and every step down from there loses points until about 42. Nudging a reasonable answer never gets you to 14. You have to ask for the best height from scratch.

And 51 was reasonable, for a different question. If nobody changed height for the second flight, my best reply would be 53, and 51 would beat 14. I had answered the first flight's question twice.

The exact scoring engine is in [`analysis/`](./analysis/). Run `fit.py` with seeds 0 to 14, then `compare.py` and `stand_pat.py`. `hide.py` runs the harder tests.
