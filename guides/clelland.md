# What Alaska’s rankings tell us about STAR and Approval

Nick Begich came last in first choices and would have beaten either rival in a direct contest. That follows from the published reconstruction of Alaska’s August 2022 special U.S. House election. What voters would have scored or approved requires assumptions.

Jeanne N. Clelland examines the difference in [*Ranked Choice Voting and Condorcet Failure in the Alaska 2022 Special Election*](https://arxiv.org/html/2303.00108v2) ([13-page PDF](https://arxiv.org/pdf/2303.00108v2)). This guide uses version 2, dated April 11, 2024.

## One election, four ways to count

| Method | Winner | How we know |
| --- | --- | --- |
| [RCV-IRV](https://masiarek.github.io/star-voting-library/06_Other/RCV_IRV/concepts/RCV-IRV-confusing-name.html), or instant runoff | Mary Peltola | [Official result](https://www.elections.alaska.gov/results/22SSPG/RcvDetailedReport.pdf#page=2). She beat Sarah Palin 91,266–86,026 after Begich left. |
| Ranked Robin | Nick Begich | Applying the head-to-head rule to Clelland’s Table 4 gives Begich two wins. This is our calculation. |
| STAR Voting | Begich favored in Clelland’s model | His strong second-place support usually puts him in the automatic runoff under her assumptions. His actual scores are unknown. |
| Approval Voting | Peltola favored in Clelland’s assessment | She starts ahead if everyone approves only their first choice. The outcome depends on who approves a second candidate. |

## The 81,456 preferences that never transferred

[Table 4](https://arxiv.org/html/2303.00108v2#S3.T4) groups the rankings. Of the voters who put Palin first, 34,049 put Begich next. Of those who put Peltola first, 47,407 put Begich next. Together that makes **81,456 second choices**. Those ballots counted for their favorites through the final. Begich was already out.

Compare each pair directly, treating a listed candidate as preferred to an omitted one. A ballot with neither candidate ranked takes no side.

| Comparison | How Begich gets his total | Opponent | Begich’s share among those expressing a preference |
| --- | --- | ---: | ---: |
| Begich vs Peltola | 53,810 + 34,049 = 87,859 | 79,451 | 52.51% |
| Begich vs Palin | 53,810 + 47,407 = 101,217 | 63,618 | 61.41% |

This makes Begich the **Condorcet winner**, the candidate who beats each rival head-to-head. The table uses reconstructed comparisons. Only Peltola and Palin met in the official final. See [the official count and the reconstruction](alaska.md).

The **11,290** Begich-first votes that did not transfer are a separate issue. The official report splits them into 11,243 exhausted and 47 overvotes. They account for the difference between Peltola’s 51.48% of final active votes and 48.40% of initial active votes.

## Why the STAR model favors Begich

In [Section 5](https://arxiv.org/html/2303.00108v2#S5), Clelland assumes five stars for a favorite, zero for a last or omitted candidate and one to four for a second choice. The two highest score totals advance. A ballot then supports whichever finalist it scored higher. With those assumptions, every recorded comparison is preserved.

Begich starts with 53,810 × 5 = **269,050 stars**. Palin can reach at most **421,657**. If Begich’s 81,456 second-place voters give him an average of at least 1.88 stars, he beats even that ceiling. He must then make the runoff, where he beats either rival.

That is a **sufficient condition**. He can win with less. If every second choice gets one star, Begich still outpoints Palin 350,506 to 326,563. But if Begich gets one star when second while both rivals get four when second, he misses the runoff and Peltola wins. [Compare the full scores](alternatives.md#would-star-have-changed-alaska).

Clelland considers a large difference in scoring habits unlikely. That is a judgment about voter behavior. The rankings cannot supply a numerical probability.

## Checking the Approval threshold

In [Section 4](https://arxiv.org/html/2303.00108v2#S4), each person approves their favorite. The 56,309 people who ranked only one name stop there. The remaining 132,273 may approve a second candidate. All three candidates can win under different patterns of approval.

For the paper’s simpler model, let *p* be the same fraction of each group with a second choice who approve it. The model gives Begich **53,810 + 81,456 × p** approvals and Peltola **75,799 + 19,119 × p**. Palin starts behind Peltola and cannot catch her at any common rate from zero through 100%.

Begich must close a gap of 21,989. He has 62,337 more second choices. The break-even rate is **21,989 ÷ 62,337 ≈ 35.27%** of voters who listed a second choice. Just above that rate, Begich leads.

**Our arithmetic check.** The paper reports approximately 1.36 approvals per ballot. At a 36% rate, that is the mean for voters who listed a second choice. Across all 188,582 ballots, including those with just one name, the mean is **1 + 0.36 × 132,273 ÷ 188,582 ≈ 1.25**. At the exact break-even rate it is about 1.247. This distinction matters when comparing the threshold with overall averages from other cities. It leaves the head-to-head counts unchanged.

## November was different

[Section 6](https://arxiv.org/html/2303.00108v2#S6) examines the November general election. Comparing the same three main candidates, Peltola now beats Palin **54.96%** to **45.04%** and Begich **55.41%** to **44.59%** among voters with a preference. The official winner was also the head-to-head winner.

The author emphasizes the rarity of this failure in [the sample discussed in Section 7](https://arxiv.org/html/2303.00108v2#S7). Of [182 U.S. elections studied](majoritarian-failure.md), 181 had a head-to-head winner and two missed that winner. The August result disproves a guarantee. It does not tell us what will happen in every competitive race.

For a small election you can count by hand, see [the eleven-voter example](vote-splitting.md) and [the center squeeze diagram](center-squeeze.md).
