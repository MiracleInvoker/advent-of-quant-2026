# Day 6, 6 Dec — The North Pole Commodity Exchange

Set by Vineel

Christmas Eve is coming, and Santa has given each elf **100 gold coins** to invest on the North Pole Stock Exchange. The elf whose coins grow the most gets the best spot on the sleigh.

Split your 100 coins across any of the five commodities below, in whole coins, as long as the total is exactly 100.

**Popularity matters at the North Pole.** When everyone has submitted, the Exchange works out each commodity's ownership:

$$
\text{Ownership} = \frac{\text{total coins all elves put into the commodity}}{\text{total coins all elves invested}}
$$

| Asset                                                           | Multiplier                                                                                           |
| --------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------- |
| **🍬 Candy Bonds**: Santa's savings account                     | Always 1.5x                                                                                          |
| **🦌 Reindeer Power**: Fuel for the sleigh.                     | 2x if ownership is above 40%, otherwise 1x                                                           |
| **🧸 Toy Factory**: Shares in the toy factory                   | 3x, but if ownership is above 25%, the factory is overrun and it pays 0.5x                           |
| **❄️ Snowcoins**: The North Pole's popular new digital currency | 5x, but if ownership is above 20%, it melts and pays 0x                                              |
| **🧯 Meltdown Insurance**: Protection against Snowcoin melting  | 0x if Snowcoin holds up. If Snowcoins melts, pays 4x, or only 2x if Insurance ownership is above 15% |

**Rules**

- "Above" means strictly above: exactly 20% Snowcoin ownership does not melt it.
- Each multiplier is applied to the coins you put into that asset.
- Your final portfolio is the total of all your holdings after multipliers.

## Scoring

**Advent score.** Your portfolio can end at anywhere from 0 to 500 coins. It's converted to an Advent score from 0 to 100 based on your rank among all elves:

$$
\text{Your advent score} = 100 \times \frac{\text{elves you beat} + \tfrac{1}{2} \times \text{elves you tie}}{\text{total elves} - 1}
$$

Day 6 was scored this way, before the points curve. From day 13, your place sets your points.

---

| Your coins | Place        | Points |
| ---------- | ------------ | ------ |
| 112.5      | 175th of 469 | +61.9  |

Ahead of 285, level with 9, behind 174.

## Results

| Answers | Best coins | Median coins |
| ------- | ---------- | ------------ |
| 469     | 200        | 105          |

| Asset                 | Owned | Paid | Avg | You |
| --------------------- | ----- | ---- | --- | --- |
| 🍬 Candy Bonds        | 21.4% | 1.5x | 21  | 75  |
| 🦌 Reindeer Power     | 5.9%  | 1x   | 6   | 0   |
| 🧸 Toy Factory        | 26.0% | 0.5x | 26  | 0   |
| ❄️ Snowcoins          | 20.7% | 0x   | 21  | 25  |
| 🧯 Meltdown Insurance | 26.0% | 2x   | 26  | 0   |

**Best plan sent**

🧯 Meltdown Insurance 100

200 coins, sent by 18

**Best possible against this room**

🧯 Meltdown Insurance 100

200 coins

### Most common answers

|             |     |
| ----------- | --- |
| 0,0,0,0,100 | 18  |
| 0,0,0,100,0 | 17  |
| 0,0,100,0,0 | 8   |
| 0,100,0,0,0 | 5   |
| 0,0,30,0,70 | 4   |

## Explanation

**Floor.** Candy Bonds guarantee one ends with 150 coins atleast.

**Hedge.** Exactly one of Snowcoin and Insurance pays. 45 Snowcoin + 55 Insurance pays 225 if Snowcoin holds, 220 if it melts. That locks in 220 against the Candy Bond's 150, but only while Insurance stays at or below 15%. Crowded, it pays 2x, and the hedge falls to 110.

**Coordination.** Reindeer pays 2x only if over 40% of coins join, else 1x. A room with 20% Snowcoin, 25% Toy Factory and the rest in Reindeer earns everyone at least 2x, but every elf would rather be in Snowcoin, and that melts it.
