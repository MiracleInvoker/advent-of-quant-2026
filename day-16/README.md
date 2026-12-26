# Day 16, 16 Dec — The Ice Quarry

Set by Soumya

Nineteen gems lie frozen in the lake behind the workshop, and every elf is digging tonight to make Mrs Claus the finest necklace. A gem dug by a crowd is shared by the crowd, and some elves would rather pick pockets than pick ice.

**The gems.** Gem $n$ is worth $n$ sparkles, so gem 1 is worth 1 and gem 19 is worth 19, **190** in all.

**Your energy.** You have **50** energy. Any energy you don't spend is wasted.

**Digging.** Digging a gem costs **5** energy, and you can dig each gem at most once. A gem is shared equally by everyone who digs it. A gem nobody digs stays in the ice.

**Stealing.** A thief ticket costs **2** energy. If anyone steals, the thieves take **20%** of every digger's haul. All stolen sparkles are pooled and shared out in proportion to thief tickets. If nobody steals, the diggers keep everything.

**Your score.**

$$
\text{score} = 80\% \times \text{your dug sparkles} + \text{your share of the thieves' pool}
$$

_Example._ You dig gems 19, 15, 8 and 3 (20 energy) and buy 15 thief tickets (30 energy). Gem 19 is dug by 120 elves, gem 15 by 90, gem 8 by 50 and gem 3 by 10. Your dig is worth $\frac{19}{120} + \frac{15}{90} + \frac{8}{50} + \frac{3}{10} \approx 0.785$, and you keep 80% of it: 0.628. The thieves' pool is 38 sparkles, split over 1,500 tickets, so your 15 tickets get 0.38. Your score is about **1.01**.

**Everyone at once.** Every elf digs and steals at the same midnight.

## Scoring

**Advent score.** You place by your score, and your place sets your points on the points curve.

**Points curve**

$P = 30 + 70 \cdot \dfrac{1 - u}{1 + 2u}$, where $u$ is the share ahead of you

| Rank    | Points  |
| ------- | ------- |
| 1st     | 100     |
| Top 10% | 82.5    |
| Top 20% | 70      |
| Top 30% | 60.625  |
| Top 40% | 53.3333 |
| You     | 50.11   |
| Top 50% | 47.5    |
| Top 60% | 42.7273 |
| Top 70% | 38.75   |
| Top 80% | 35.3846 |
| Top 90% | 32.5    |
| Last    | 30      |

---

| Sparkles | Place        | Points |
| -------- | ------------ | ------ |
| 0.554    | 159th of 350 | +50.1  |

You dug 19, 18, 17, 16, 15, 11, 9, 7 and bought 5 thief tickets: 0.44 kept from digging, 0.114 from the thieves' pool. Ahead of 191, level with 0, behind 158.

## Results

| Answers | Elves | Best  | Median |
| ------- | ----- | ----- | ------ |
| 350     | 350   | 0.607 | 0.55   |

230 elves bought 1,663 thief tickets. The pool was 38 sparkles, 0.023 a ticket. The night's best dug 19, 18, 17, 16, 15, 14, 13, 12, 11, 10 with 0 tickets.

| Gem | Worth |         | Elves who dug it | Each digger's share |
| --- | ----- | ------- | ---------------- | ------------------- |
| 1   | 1     |         | 20               | 0.05                |
| 2   | 2     |         | 25               | 0.08                |
| 3   | 3     |         | 52               | 0.058               |
| 4   | 4     |         | 76               | 0.053               |
| 5   | 5     |         | 92               | 0.054               |
| 6   | 6     |         | 113              | 0.053               |
| 7   | 7     | Digging | 132              | 0.053               |
| 8   | 8     |         | 155              | 0.052               |
| 9   | 9     | Digging | 195              | 0.046               |
| 10  | 10    |         | 121              | 0.083               |
| 11  | 11    | Digging | 170              | 0.065               |
| 12  | 12    |         | 143              | 0.084               |
| 13  | 13    |         | 189              | 0.069               |
| 14  | 14    |         | 193              | 0.073               |
| 15  | 15    | Digging | 194              | 0.077               |
| 16  | 16    | Digging | 236              | 0.068               |
| 17  | 17    | Digging | 227              | 0.075               |
| 18  | 18    | Digging | 219              | 0.082               |
| 19  | 19    | Digging | 228              | 0.083               |

Under each gem: elves who dug it, then each digger's share before the thieves' cut.
