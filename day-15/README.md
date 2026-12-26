# Day 15, 15 Dec — The Snowman Contest

Set by Madhav

The elves are building snowmen on the village green tonight, three at a time, and the tallest one still standing wins. Every snowball makes a snowman taller, and every snowball makes it wobblier.

**Building.** You roll a fair 10-sided die again and again. A roll of **2 to 10** adds that many snowballs to your snowman. A roll of **1** topples it, and a toppled snowman has height **0**.

**Your target.** Choose a target height, any whole number. You keep rolling until your snowman is at least that tall, then stop.

_Example._ Your target is 20. You roll 8, 3 and 10, so your snowman stands at **21** and you stop. Had you rolled 8, 3 and 1, it would have toppled at 11.

**Each contest.** Three elves build at once, each to their own target. The tallest standing snowman wins. Snowmen level at the top share the win, so two of them get half a win each. If all three topple, nobody wins.

**Everyone against everyone.** At midnight you meet every pair of other elves in a contest of three. Nothing is actually rolled: Santa works out your exact chance of winning each contest. Your win rate is your average share of a win over all your contests.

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
| Top 30% | 60.625  |
| Top 40% | 53.3333 |
| Top 50% | 47.5    |
| Top 60% | 42.7273 |
| Top 70% | 38.75   |
| You     | 37.94   |
| Top 80% | 35.3846 |
| Top 90% | 32.5    |
| Last    | 30      |

---

| Win rate | Place        | Points |
| -------- | ------------ | ------ |
| 29.26%   | 267th of 376 | +37.9  |

You aimed for 21, so your snowman toppled 34.2% of the time. You won about 20,520.2 of your 70,125 contests. Ahead of 99, level with 10, behind 266.

## Results

| Answers | Elves | Best   | Median |
| ------- | ----- | ------ | ------ |
| 376     | 376   | 30.67% | 30.38% |

The median target was 42. Against tonight's room, the best target was 46, winning 30.66% of contests.

Win rate for each target against tonight's room, yours in purple, the best in green

| Target | Win rate |      |
| ------ | -------- | ---- |
| 1      | 24.0723% |      |
| 2      | 24.0723% |      |
| 3      | 24.0242% |      |
| 4      | 24.0132% |      |
| 5      | 24.0468% |      |
| 6      | 24.1411% |      |
| 7      | 24.3143% |      |
| 8      | 24.5843% |      |
| 9      | 24.9599% |      |
| 10     | 25.4461% |      |
| 11     | 26.0043% |      |
| 12     | 26.3193% |      |
| 13     | 26.6995% |      |
| 14     | 27.0634% |      |
| 15     | 27.4134% |      |
| 16     | 27.7530% |      |
| 17     | 28.0867% |      |
| 18     | 28.4045% |      |
| 19     | 28.7021% |      |
| 20     | 28.9847% |      |
| 21     | 29.2647% | You  |
| 22     | 29.5402% |      |
| 23     | 29.8065% |      |
| 24     | 30.0423% |      |
| 25     | 30.2466% |      |
| 26     | 30.4175% |      |
| 27     | 30.5483% |      |
| 28     | 30.6264% |      |
| 29     | 30.6495% |      |
| 30     | 30.6325% |      |
| 31     | 30.5950% |      |
| 32     | 30.5415% |      |
| 33     | 30.4748% |      |
| 34     | 30.4077% |      |
| 35     | 30.3498% |      |
| 36     | 30.3050% |      |
| 37     | 30.2764% |      |
| 38     | 30.2728% |      |
| 39     | 30.2995% |      |
| 40     | 30.3530% |      |
| 41     | 30.4272% |      |
| 42     | 30.5102% |      |
| 43     | 30.5803% |      |
| 44     | 30.6260% |      |
| 45     | 30.6522% |      |
| 46     | 30.6594% | Best |
| 47     | 30.6422% |      |
| 48     | 30.5981% |      |
| 49     | 30.5348% |      |
| 50     | 30.4693% |      |
| 51     | 30.4134% |      |
| 52     | 30.3752% |      |
| 53     | 30.3614% |      |
| 54     | 30.3721% |      |
| 55     | 30.4027% |      |
| 56     | 30.4430% |      |
| 57     | 30.4844% |      |
| 58     | 30.5137% |      |
| 59     | 30.5091% |      |
| 60     | 30.4567% |      |
| 61     | 30.3530% |      |
| 62     | 30.1958% |      |
| 63     | 29.9832% |      |
| 64     | 29.7201% |      |
| 65     | 29.4161% |      |
| 66     | 29.0805% |      |
| 67     | 28.7213% |      |
| 68     | 28.3424% |      |
| 69     | 27.9458% |      |
| 70     | 27.5356% |      |
| 71     | 27.1159% |      |
| 72     | 26.6908% |      |
| 73     | 26.2644% |      |
| 74     | 25.8394% |      |
| 75     | 25.4175% |      |
| 76     | 24.9999% |      |
| 77     | 24.5877% |      |
| 78     | 24.1811% |      |
| 79     | 23.7806% |      |
| 80     | 23.3859% |      |
| 81     | 22.9968% |      |
| 82     | 22.6126% |      |
| 83     | 22.2324% |      |
| 84     | 21.8566% |      |
| 85     | 21.4857% |      |
| 86     | 21.1198% |      |
| 87     | 20.7593% |      |
| 88     | 20.4045% |      |
| 89     | 20.0556% |      |
| 90     | 19.7126% |      |
| 91     | 19.3752% |      |
| 92     | 19.0433% |      |
| 93     | 18.7168% |      |
| 94     | 18.3958% |      |
| 95     | 18.0802% |      |
| 96     | 17.7699% |      |
| 97     | 17.4650% |      |
| 98     | 17.1654% |      |
| 99     | 16.8713% |      |
| 100    | 16.5827% |      |

| Target   | Elves | Average win rate |
| -------- | ----- | ---------------- |
| 1-10     | 27    | 24.7%            |
| 11-20    | 45    | 27.18%           |
| 21-30    | 51    | 29.98%           |
| 31-40    | 46    | 30.4%            |
| 41-50    | 67    | 30.57%           |
| 51-60    | 91    | 30.46%           |
| 61-70    | 35    | 29.56%           |
| 71-80    | 4     | 24.82%           |
| 81-100   | 4     | 20.58%           |
| Over 100 | 6     | 12.98%           |
