# Can precincts count Ranked Pairs locally?

**Yes.** Each precinct counts how many voters prefer each candidate over each rival. Add the corresponding counts. Then apply Ranked Pairs once to the combined table. Individual ballots can stay in their precincts.

This is called **second-order precinct summability**. The number of counts grows with the square of the number of candidates. [RCV-IRV](https://masiarek.github.io/star-voting-library/06_Other/RCV_IRV/concepts/RCV-IRV-confusing-name.html), the instant runoff count, needs additional information about [which ballots transfer after each elimination](audits.md).

## Two precincts, 200 voters

Each precinct has 100 voters. In this invented example, A > B > C means a voter prefers A to B and B to C. It also tells us the voter prefers A to C.

| Ranking | North | South |
| --- | ---: | ---: |
| A > B > C | 40 | 27 |
| A > C > B | 12 | 10 |
| B > C > A | 34 | 41 |
| C > A > B | 14 | 22 |

Count each of the three possible matchups in each precinct. For A over B in North, add 40 + 12 + 14 = 66. Only the 34 voters in the third row prefer B to A.

| Matchup | North | South | Combined |
| --- | ---: | ---: | ---: |
| A vs B | 66–34 | 59–41 | 125–75 |
| A vs C | 52–48 | 37–63 | 89–111 |
| B vs C | 74–26 | 68–32 | 142–58 |

A **pairwise matrix** displays the same totals. Read across a row to find how many people prefer that candidate to the candidate at the top of the column.

| Preferred candidate | Over A | Over B | Over C |
| --- | ---: | ---: | ---: |
| A | — | 125 | 89 |
| B | 75 | — | 142 |
| C | 111 | 58 | — |

## Why A wins a cycle

A beats B, B beats C, and C beats A. Everyone wins once. There is no candidate who beats everyone else. Simply counting victories gives a three-way tie.

Here we use [Ranked Pairs by victory margin](https://pref-voting.readthedocs.io/en/latest/margin_based_methods.html). **Lock** means keep one candidate ahead of another in the final order. Take the strongest victories first, skipping any that would create a loop.

| Order | Victory | Margin | Decision |
| ---: | --- | ---: | --- |
| 1 | B over C | 142 − 58 = 84 | Keep B ahead of C. |
| 2 | A over B | 125 − 75 = 50 | Keep A ahead of B. |
| 3 | C over A | 111 − 89 = 22 | Skip. C → A → B → C would be a loop. |

**A wins.** The locked order is A, B, C. All margins differ, so the example needs no rule for equally strong victories. Specify that rule in advance in a real election. Ranked Robin also compares every pair, but its win count needs its own tie procedure here.

## Three pairs or six numbers?

Both descriptions can be useful. **The support matrix is asymmetric.** A over B is 125. B over A is 75. A *margin* table has opposite signs, +50 and −50. One signed margin per pair suffices for this margin version with a tie order fixed in advance.

With strict complete rankings, turnout minus 125 gives the reverse count of 75. With ties or omissions, 200 − 125 could include people with no preference. Keep both directions plus the total number of eligible ballots to report those separately.

| Candidates | Pairs or signed margins | Counts in both directions |
| ---: | ---: | ---: |
| 3 | 3 | 6 |
| 5 | 10 | 20 |
| 10 | 45 | 90 |
| 20 | 190 | 380 |

For *c* candidates there are *c(c − 1)/2* pairs and *c(c − 1)* directional counts. The number of counters is O(c²). With *V* voters they use O(c² log₂(V + 1)) bits. Only the digits needed for each count grow with turnout. [More on summability](https://electowiki.org/wiki/Summability_criterion).

## Can A win both districts and lose overall?

Yes, even though the matrices add perfectly. This is the **consistency** or **reinforcement** test. If a rule elects the same winner in two separate groups, must that candidate also win when the groups are combined?

Take [Warren D. Smith’s four-candidate example](https://rangevoting.org/CondNonAdd.html). Here ABCD abbreviates A > B > C > D.

| Voters per district | East | West |
| ---: | --- | --- |
| 3 | ABCD | ADCB |
| 2 | BCAD | DCAB |
| 2 | CABD | CADB |

In East, D is last on every ballot. A beats B 5–2 and B beats C 5–2. Both victories lock in either order. C's 4–3 win over A gets skipped. **A wins East.** Swap B and D and the same reasoning elects **A in West**.

| Combined matchup | East | West | Together |
| --- | ---: | ---: | ---: |
| C vs A | 4–3 | 4–3 | 8–6 |
| C vs B | 2–5 | 7–0 | 9–5 |
| C vs D | 7–0 | 2–5 | 9–5 |

**C wins the combined count** by beating all three rivals. The local comparison counts were enough to prove it. Local winner names alone would have led us astray. This is why a change of winner after merging precincts cannot by itself prove a failure of summability.
