# Bonus round 4, 20 to 22 Dec — The Lowest Unique Gift

Strategy

Set by Madhav

Santa has one gift left for each room of elves, and an odd way of giving it out. Every elf names a number at the same time, and the gift goes to the elf who named the **lowest number nobody else named**. Elves who name the same number cancel each other out.

**Each round.** Every elf in the room picks a whole number from **1** to **100**. The lowest number that **exactly one** elf picked wins the round for that elf. If every number was picked more than once, nobody wins.

_Example._ Five elves pick 1, 1, 2, 3 and 3. Two elves picked 1, so it doesn't count. 2 was picked once, so that elf wins.

**Rooms.** You're put in a room of about **15** elves for **20 rounds**. Then everyone is reshuffled into new rooms, **500** times over, so you play 10,000 rounds.

**Your strategy.** Write `strategy(rnd, hist, u)` and return your pick.

- `rnd` is the round in your current room, from 1 to 20.
- `hist` is a list of 101 numbers: `hist[k]` is how many elves in your room picked `k` last round, you included. In round 1 it's all zeros.
- `u` is a random number from 0 to 1, fresh on every call, so you can mix your picks.

```python
def strategy(rnd, hist, u):
    # 1, 2 or 3, each a third of the time
    return 1 + int(u * 3)
```

### Scoring

You're ranked by the rounds you win, and your place sets your points. Your payoff is shown as wins per round.

### Code details

- A float is truncated to an int, so 2.9 picks 2.
- `hist[0]` is always 0.
- Your function can't remember anything between calls: last round's histogram is all you see of the past.
- Lists work with `len`, `sum`, `min`, `max`, `in` and slices like `hist[1:11]`, but not methods like `hist.index(1)`.
- A move that errors, takes more than 20 ms or returns anything outside 1 to 100 sits that round out. If more than 5% of your moves fail, you score 0.

## Scoring

You place by your payoff, and your place sets your points on the same curve as the daily puzzles. Each round's score replaces your worst day if it's higher.

**Points curve**

$P = 30 + 70 \cdot \dfrac{1 - u}{1 + 2u}$, where $u$ is the share ahead of you

| Rank    | Points  |
| ------- | ------- |
| 1st     | 100     |
| Top 10% | 82.5    |
| You     | 76.39   |
| Top 20% | 70      |
| Top 30% | 60.625  |
| Top 40% | 53.3333 |
| Top 50% | 47.5    |
| Top 60% | 42.7273 |
| Top 70% | 38.75   |
| Top 80% | 35.3846 |
| Top 90% | 32.5    |
| Last    | 30      |

## What your function can use

**Your function**

`def strategy(rnd, hist, u):` returning a number from 1 to 100. Helper functions and constants like `K = 5` are fine.

**You can use**

- `if` / `elif` / `else`, `for`, `while`, `break`, `continue`
- Arithmetic, comparisons, `and` / `or` / `not`, `x if c else y`
- Lists and tuples inside a function, list comprehensions
- Comments and docstrings

**Builtins**

`abs` `all` `any` `bool` `enumerate` `float` `int` `len` `max` `min` `range` `round` `sorted` `sum` `zip`

**math**, always as `math.name`

`acos` `acosh` `asin` `asinh` `atan` `atan2` `atanh` `ceil` `comb` `copysign` `cos` `cosh` `degrees` `dist` `e` `erf` `erfc` `exp` `expm1` `fabs` `factorial` `floor` `fmod` `frexp` `fsum` `gamma` `gcd` `hypot` `inf` `isclose` `isfinite` `isinf` `isnan` `isqrt` `lcm` `ldexp` `lgamma` `log` `log10` `log1p` `log2` `modf` `nan` `nextafter` `perm` `pi` `pow` `prod` `radians` `remainder` `sin` `sinh` `sqrt` `tan` `tanh` `tau` `trunc` `ulp`

**Not allowed**

`import`, strings, `lambda`, `class`, `try`, `with`, `global`, `is`, dicts and sets, default arguments, and names starting with `_`. Top-level values must be constants.

**Limits**

50 ms per call and 8,000 characters. An error, timeout or invalid value counts as 0 for that input. Over 5% of inputs failing scores 0.

---

| Payoff | Place       | Points |
| ------ | ----------- | ------ |
| 0.0678 | 39th of 263 | 76.4   |

Replaces your worst daily score if it's higher.

## Results

| Entries | Best payoff | Median payoff |
| ------- | ----------- | ------------- |
| 263     | 0.0852      | 0.0623        |

## Winning numbers

| 1   | 2   | 3   | 4   | 5   | 6   | 7   | 8   | 9   | 10  | 11  | 12  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 15% | 18% | 18% | 12% | 13% | 11% | 6%  | 3%  | 2%  | 1%  | 0%  | 0%  |

Share of won rounds taken by each number.

## How elves played

Every strategy also answered the same test rounds: round 1, then after a typical room and after a room crowded on the low numbers, over many values of u. Each row is how often it picked that number.

| Pick                                   | You | Best | Room |
| -------------------------------------- | --- | ---- | ---- |
| 1                                      | 4%  | 0%   | 17%  |
| 2                                      | 4%  | 0%   | 16%  |
| 3                                      | 1%  | 100% | 13%  |
| 4                                      | 3%  | 0%   | 18%  |
| 5                                      | 27% | 0%   | 14%  |
| 6-10                                   | 61% | 0%   | 20%  |
| 11+                                    | 0%  | 0%   | 3%   |
| Average pick, round 1                  | 4.6 | 3    | 4.5  |
| Average pick, after a typical room     | 6   | 3    | 4.1  |
| Average pick, after a room crowded low | 5   | 3    | 4.8  |

| Style                       | Elves | Average | Best   |
| --------------------------- | ----- | ------- | ------ |
| Always 1                    | 9     | 0.0574  | 0.0631 |
| Always the same number      | 12    | 0.0654  | 0.0852 |
| Random, ignores the history | 59    | 0.0638  | 0.0783 |
| Changes by round only       | 4     | 0.0571  | 0.0631 |
| Reads the history (You)     | 179   | 0.0616  | 0.0809 |

## Top strategies

### 1st 0.0852

```python
def strategy(rnd, hist, u):
    return 3
```

### 2nd 0.0809

```python
def strategy(rnd, hist, u):
    if len(hist) > 6 and hist[6] >= 3 and (u < 0.7):
        return 5
    return 6
```

### 3rd 0.0803

```python
def strategy(rnd, hist, u):
    if rnd == 1:
        return 2
    for i in range(1, min(11, len(hist))):
        if hist[i] == 0:
            return i
    for i in range(1, min(11, len(hist))):
        if hist[i] == 1:
            return i
    return 2
```

## Explanation

**No number is best on its own, only against this room.** A pick wins when it is the lowest that nobody else chose, so what matters is where the other elves' bots go.

**Chasing gaps.** 179 of the 263 bots read last round's numbers. Most of them reacted the same way: when 1 got crowded, they moved up to 2 or 4. So a number that looked free last round was often crowded this round. Bots that read the history won 6.16% of their rounds on average, slightly fewer than bots that picked at random (6.38%).

**The quiet number.** In the test rounds, the room picked 3 only 13% of the time, less than any other number from 1 to 5. Yet 3 took 18% of all won rounds. The winning bot was just `return 3`: it sat on that number every round and won 8.5% of its rounds, against an average of 6.2%.

**Stay low.** With 15 bots in a room, someone almost always has a lower unique number than 11. Picks of 11 or more won only about 1% of rounds.

**The lesson.** In a crowd game, being different beats being clever. A simple rule nobody else used beat 179 bots trying to outthink each other.

## Your submission

```python
def strategy(rnd, hist, u):
    if rnd == 1:
        start = [0.14, 0.29, 0.35, 0.47, 0.56, 0.68, 0.89]
        for i in range(7):
            if u < start[i]:
                return i + 1
        return 8
    # Fitted scores for the eight lowest choices.
    pairs = [
        [2690628,2964362,1542283,2675833,2553657,2693147,2636755,2560932],
        [2737065,2851980,2631698,2627446,2656337,2739507,2563459,2600117],
        [2673541,2859229,2499793,2388206,2536529,2683319,2604965,2546284],
        [2673491,2602567,2634347,2495756,2639235,2710167,2693032,2653906],
        [2653885,2372804,2959630,3158001,2781048,2685642,2741986,2776208],
        [2651310,2006188,2864955,3230841,3025605,2651283,2793395,3155273],
        [2756638,3091508,2360427,2622050,2692965,2710221,2516999,2817684],
        [2693111,3001039,2553574,2690568,2485192,2663760,2592746,2321352],
        [2646628,2702785,2590308,2829973,2575659,2697972,2675889,2534095],
        [2629465,2482794,2724852,2676012,2678371,2724814,2763956,2678403],
        [2624526,2213910,2832484,2600278,2822628,2705198,2822682,2908280],
        [2592651,1969508,3028122,2600505,3010905,2690403,2832529,3309328],
        [2844418,3081893,2367771,2668440,2656296,2353206,2570768,2578093],
        [2690689,2903216,2602474,2817703,2602557,2908249,2551178,2507158],
        [2663750,2648995,2624548,2790888,2668590,2688172,2653889,2595222],
        [2641711,2424108,2773762,2605156,2785962,2773690,2734620,2719961],
        [2619639,2169892,2881402,2468305,2861765,2710064,2793343,2839814],
        [2582909,1817880,2964541,2514932,2974234,2538848,2842275,2922977],
        [2842223,2969250,2533978,3093899,2700307,2551264,2510008,2492532],
        [2724897,2917918,2602467,2871493,2543874,2517064,2558400,2538951],
        [2668602,2649009,2622112,2727311,2639234,2759079,2634342,2602568],
        [2666107,2436356,2678440,2566013,2798189,2847044,2719951,2727327],
        [2604928,2226145,2737192,2460948,2893548,2876295,2786050,2861842],
        [2582880,1869235,2778837,2329051,3013358,2939780,2813022,2935247],
        [2837250,2944821,2668482,2949675,2795658,2543881,2612290,2595207],
        [2712657,2781024,2644053,2849502,2521885,2531795,2631925,2573191],
        [2668582,2605032,2671027,2707771,2622138,2749290,2690608,2661254],
        [2614750,2421703,2749352,2553806,2734637,2851901,2766419,2785999],
        [2580483,2257934,2810527,2456095,2832431,2878721,2817791,2859376],
        [2538904,1962109,2754327,2353546,2866617,2898231,2849556,2830048],
        [2688139,2954631,2692972,2883677,2812836,2504798,2494988,2712552],
        [2859305,2719902,2644101,2798191,2604975,2607482,2751715,2680809],
        [2675899,2580591,2646616,2658893,2729733,2771247,2688166,2739503],
        [2575620,2482824,2690680,2524509,2788434,2812764,2710193,2790870],
        [2482704,2333715,2683383,2385266,2805552,2864069,2688188,2822667],
        [2365394,2201627,2556229,2361139,2724813,2805424,2712578,2668603],
        [2761482,2812852,2690558,2759016,2756586,2609919,2617252,2732171],
        [2688121,2612380,2680825,2690636,2763920,2653914,2697933,2746781],
        [2648987,2458358,2629535,2610030,2771327,2754135,2697944,2771308],
        [2570750,2340992,2629557,2546574,2754225,2842158,2719953,2761565],
        [2536562,2230926,2475481,2559016,2644172,2793283,2719921,2634428],
        [2507352,2238083,2240379,2503159,2416721,2744467,2719795,2196733],
        [2785899,2666186,2729714,2749269,2737045,2675881,2646622,2778637],
        [2680765,2536600,2734642,2702900,2734607,2712557,2705296,2793326],
        [2661221,2416771,2644190,2644327,2668631,2749247,2710159,2734615],
        [2548838,2377561,2424103,2691062,2428981,2715070,2734522,2499843],
        [2527041,2355418,2230550,2642284,2240631,2680930,2793060,2201552],
        [2526973,2274692,1858796,2441954,2355514,2712647,2607253,1759048],
        [2783576,2917903,1525174,2646474,2578050,2610018,2592765,2468037],
        [2619740,2629408,2612316,2162377,2627081,2695588,2773679,5976652],
        [2547834,2549953,2714971,1876458,2372804,2693163,2712523,2340934],
        [2583155,2653819,2565851,2519457,2260284,2726577,2767385,2490038],
        [2608815,2656277,2536479,2741958,3800627,2870438,2749197,2480285],
        [2558675,2682019,2490013,2844661,4937590,2871657,2695432,2458270],
        [2475499,2758933,2482724,2878862,2323944,2896053,2556048,2535062],
        [2839768,2758979,2450935,2817745,2468221,2942549,2631864,2526651],
        [2710151,2785918,2707514,2720324,2702805,2697925,2624576,2644116],
        [2712542,2490164,2856855,2788335,2864199,2773683,2690649,2761555],
        [2690518,2541508,2675972,2702802,2805521,2597625,2710244,2739546],
        [2673429,2565950,2605076,2595224,2790874,2514477,2715093,2700416],
        [2663658,2597740,2717548,2773707,2783526,2793154,2685640,2854464],
        [2673438,2688225,2729770,2658786,2817740,2827444,2712625,2812879],
        [2556056,2754210,2737102,2695465,2842266,2739438,2548828,2793328],
        [2800558,2678425,2719980,2666122,2795852,2793245,2607507,2798247],
        [2629414,2424089,2646619,2695652,2746834,2656340,2600157,2663741],
        [2602616,2722326,2661160,2795682,2573264,2639299,2776131,2568307],
        [2746777,2751769,2790860,2553817,2790919,2744321,2543931,2763996],
        [2712594,2820198,2516931,2610016,2673453,2685682,2570800,2724834],
        [2719926,2807973,2690620,2675808,2646571,2671014,2587912,2468107],
        [2715097,2754115,2693057,2700286,2805488,2739486,2583017,2722376],
        [2712563,2702811,2724837,2675880,2722368,2629513,2587849,2722392],
        [2700408,2617275,2700385,2680787,2570790,2587933,2585494,2737046],
        [2771236,2565858,2700380,2668569,2568330,2627018,2710158,2717502],
        [2675918,2541463,2705273,2653910,2695466,2644124,2673486,2702754],
        [2565901,2573239,2683264,2661234,2697887,2641687,2695486,2690617],
        [1081800,1793305,1685707,1526752,1492538,1375171,1306695,1277390],
    ]
    w = [[x//2445 - 1093 for x in r] + [x%2445 - 1093 for x in r] for r in pairs]
    n = sum(hist[1:]) - 15
    wide = sum(hist[12:])
    v = [w[64][j] + n*w[65][j] + wide*w[66][j] for j in range(16)]
    gap = 0
    winner = 0
    m = len(hist)
    for i in range(8):
        c = hist[i+1] if i+1 < m else 0
        row = w[6*i + int(min(max(c,0),5))]
        v = [v[j] + row[j] for j in range(16)]
        if c == 0 and gap == 0:
            gap = 1
            v = [v[j] + w[48+i][j] for j in range(16)]
        if c == 1 and winner == 0:
            winner = 1
            v = [v[j] + w[56+i][j] for j in range(16)]
    v = [math.tanh(a/200) for a in v]
    scores = [w[75][i] + sum([v[j]*w[67+i][j] for j in range(16)]) for i in range(8)]
    best = 0
    for i in range(1,8):
        if scores[i] > scores[best]:
            best = i
    return best + 1
```
