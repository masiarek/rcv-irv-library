# Spoiled, rejected or still counting?

A wrong mark, a replaced paper ballot and a vote missing from the last round are three different things. Combining them into one error rate can mislead readers.

## Three meanings of “spoiled”

| Stage | What happened | How to describe it |
| --- | --- | --- |
| Before casting | The voter returned a damaged or mismarked paper and received a replacement. | Spoiled and replaced. The original stays outside the count. |
| After casting | Officials could not count a vote under the applicable rules. Some writers call this a spoilt vote. | Specify rejection of the whole ballot or invalidity in one contest. Other races can still count. |
| Verification exercise | A voter challenges an encrypted ballot so its contents can be checked. | Challenged and excluded from the tally. This is a deliberate check, distinct from a marking mistake. |

[Elections Canada’s recount handbook, page 28](https://www.elections.ca/res/loi/jud/jud_e.pdf#page=28) distinguishes returned papers from rejected ballots. The [ElectionGuard glossary](https://electionguard.vote/overview/Glossary/) explains the technical use of “spoiled” for a challenge.

In [RCV-IRV](https://masiarek.github.io/star-voting-library/06_Other/RCV_IRV/concepts/RCV-IRV-confusing-name.html) a valid first choice can count even when an overvote blocks a later transfer. A completely valid ballot can also [run out of choices](exhaustion.md). Calling either paper “thrown away” erases what actually happened in earlier rounds.

## Did one study find seven times as many spoiled ballots?

The [San Francisco comparison, Tables 1 and 2](https://rangevoting.org/SPRates.html) gives **overvote** totals for different offices in 2004. Using the printed totals gives the following rates.

| Contests | Overvotes | Denominator | Rate |
| --- | ---: | ---: | ---: |
| Ranked supervisor races, top rank | 1,347 | 223,837 | 0.602% |
| Selected choose-one races | 1,062 | 1,294,721 | 0.082% |

The ratio is about **7.34**. The absolute difference is about **0.52 percentage points**. Neither figure measures all spoiled ballots. The second denominator combines contests, so one person can contribute many times. The second table also describes an incomplete count. Different offices and completion dates make a universal multiplier hard to defend.

There are arithmetic problems in the source. The seven overvote entries sum to 1,346. In District 1, 30,721 minus 1,934 is 28,787, while the table prints 27,787. Check the [city’s election archive](https://sfelections.org/results/20041102w/index.html) before reusing individual figures.

## Is there stronger evidence of a usability cost?

Yes. [Pettigrew and Radley, Figure 4](https://link.springer.com/article/10.1007/s11109-025-10028-4) compared attempts to vote in ranked and non-ranked races on the same ballots across six election events. They reported average rejection rates of **0.04%** for non-ranked races and **0.35%** in the first ranked round. The final-round figure of **0.53%** covers only races requiring several rounds.

This is a meaningful difference even though the percentages are small. The paper also finds that about nine in ten votes with an improper mark still made the final tally. An unusual mark, a rejected vote and an intentionally blank contest require separate counts. For practical examples, compare [one skipped rank with two](reports.md) and [mark the same preferences on three ballot designs](ballot-usability.md).
