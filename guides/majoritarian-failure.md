# What 182 U.S. elections tell us about majority claims

**In 95 of 182 contests, the winner finished with half or less of the original vote.** Missing a candidate who could beat every rival head-to-head was much rarer. The researchers found two such cases. The two tests ask different questions.

Adam Graham-Squire and David McCune examined single-winner [RCV-IRV](https://masiarek.github.io/star-voting-library/06_Other/RCV_IRV/concepts/RCV-IRV-confusing-name.html) elections in [*An Examination of Ranked Choice Voting in the United States, 2004–2022*](https://arxiv.org/pdf/2301.12075.pdf). This guide follows the March 2023 version of the paper. Their [sample, pages 5–6](https://arxiv.org/pdf/2301.12075#page=5), covers mostly local offices. Every contest required counting beyond first choices. First-round majority wins were excluded.

## What counts as a majoritarian failure?

The researchers carry the count down to two candidates. They divide the winning finalist’s votes by the number of votes in the **first round**. A share of **50% or less** is what they call a *majoritarian failure*. Tallying the same votes against the smaller final total can give a majority. [Try it with 1,000 votes](majority.md).

That label describes a shortfall against a particular benchmark. It does not establish a counting error. When neither finalist appears on a ballot, we may have no evidence of a preference between them.

## Two elections, calculated both ways

The table uses the **authors’ stated totals** on [pages 3–5](https://arxiv.org/pdf/2301.12075#page=3). The official counts differ slightly. Each source gives the same conclusion about the majority.

| Contest | Winner’s final votes | Share of final active votes | Share of original votes |
| --- | ---: | ---: | ---: |
| Alaska, August 2022 U.S. House special election | Peltola 91,277 | 91,277 ÷ 177,321 = **51.5%** | 91,277 ÷ 188,583 = **48.4%** |
| San Francisco, 2020 District 7 supervisor | Melgar 18,561 | 18,561 ÷ 34,931 = **53.1%** | 18,561 ÷ 39,322 = **47.2%** |

- **Alaska.** The [state report, page 2](https://www.elections.alaska.gov/results/22SSPG/RcvDetailedReport.pdf#page=2) gives Peltola **91,266** of **177,292** final active votes, with **188,582** initially active. [Follow that count separately](alaska.md). The paper acknowledges processing differences in [footnote 2](https://arxiv.org/pdf/2301.12075#page=2). Also, adding the nine groups printed in Table 1 gives 188,571, twelve fewer than the text’s 188,583. All three versions give 48.4% to one decimal place.
- **San Francisco.** The [city’s certification table, reproduced on page 16](https://media.api.sf.gov/documents/Results_Reporting_Memo_Jerdonek_vs4A7Dl.pdf#page=16) starts at **39,332** active votes, ten more than the paper’s 39,322. Either gives Melgar 47.2%. The [round-by-round report](https://cjerdonek.github.io/rcv-results-reporter/rcv-snippets/2020-11-03/round-pages/20201201_d7_short-rounds-en.html) accounts for the full drop of 4,401 votes as 4,366 exhausted and 35 additional overvotes. [Table 2 starts after four eliminations](reversals.md#downward-reversal-in-san-francisco), when 36,626 votes remain active.

## The strongest difference involved ranking limits

With five candidates and only three ranks, a voter can use every rank correctly and still miss both finalists. With four candidates and three ranks, a voter who uses all three must include at least one finalist. That is why the paper groups races by whether the number of candidates exceeds the number of available ranks **by at least two**.

| Ballot design | At or below half the original vote | Rate |
| --- | ---: | ---: |
| At least two names must be omitted | 57 of 72 | **79.2%** |
| At most one name must be omitted | 38 of 110 | **34.5%** |
| Both groups | 95 of 182 | **52.2%** |

[Pages 13–14](https://arxiv.org/pdf/2301.12075#page=13) report average winner shares of **43.9%** and **47.7%** respectively *among those failures*. The lowest share was **24.3%** in San Francisco’s 2010 District 10 contest. The groups differ in field size and other ways. These data cannot tell us how many voters would have used more ranks if offered.

**A small discrepancy in the paper.** [Section 6](https://arxiv.org/pdf/2301.12075#page=11) gives 95 cases, consistent with 57 + 38. [Table 7](https://arxiv.org/pdf/2301.12075#page=12) prints 52.5%. Dividing the stated counts gives 52.2% to one decimal place.

## What else did the researchers find?

Only **eight contests** showed any of the other six problems the authors tested. A single contest can appear in several rows. These percentages from Table 7 overlap.

| Test | What could happen? | Reported rate |
| --- | --- | ---: |
| [Condorcet failure](clelland.md) | A candidate who beats every rival head-to-head loses. | 1.1% of 181 contests with such a candidate |
| [Spoiler](vote-splitting.md) | Removing one or more losers changes the winner. | 1.6% |
| [Upward reversal](reversals.md#upward-reversal-in-alaska) | Raising the winner makes that candidate lose. | 1.6% |
| [Downward reversal](reversals.md#downward-reversal-in-san-francisco) | Lowering a loser makes that candidate win. | 1.1% |
| [Truncation paradox](paradoxes.md) | Some voters can get a result they prefer by shortening or withholding their ballots. | 0.5% |
| Compromise | Some voters can get a preferred result by moving a compromise choice up. | 3.8% |

The last two tests concern changes to ballots. A printing limit that forces voters to omit names is a separate issue. The authors tested hypothetical changes to observed elections, with limits on which changes they could search. A possible strategy can be difficult to predict or coordinate in advance.

## A useful standard for reporting results

Ask two questions. **How many votes were still active? How many supported the winner?** Publish both numbers alongside the initial count. Investigate missing transfers separately. [A valid ballot can run out of choices](exhaustion.md), and a voter can also deliberately leave a contest between two unwanted finalists undecided. Neither the winner’s percentage nor the exhaustion total alone tells us which happened.
