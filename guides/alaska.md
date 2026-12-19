# Alaska eliminated the head-to-head winner

In Alaska’s August 2022 special U.S. House election, Mary Peltola won the official count. Nick Begich came last in first choices. In a reconstruction of the rankings, Begich beat both other candidates one on one.

This is a serious objection to [RCV-IRV](https://masiarek.github.io/star-voting-library/06_Other/RCV_IRV/concepts/RCV-IRV-confusing-name.html), or instant runoff. A compromise candidate can lose before the count puts that candidate up against either rival. It also shows why simply replacing the count with choose-one voting would not have fixed this case. Peltola led on first choices too.

## What Alaska counted

The [Division of Elections report, page 2](https://www.elections.alaska.gov/results/22SSPG/RcvDetailedReport.pdf#page=2) shows 188,582 votes initially assigned to the three candidates. Separately it lists 3,412 blanks and 295 overvotes.

| Candidate | Initial | From Begich | Final |
| --- | ---: | ---: | ---: |
| Mary Peltola | 75,799 | 15,467 | 91,266 |
| Sarah Palin | 58,973 | 27,053 | 86,026 |
| Nick Begich | 53,810 | — | Eliminated |

Of Begich's votes, 27,053 + 15,467 transferred. The report assigns **11,243 to exhausted and 47 to overvotes**. Together those 11,290 explain the drop from 188,582 to 177,292 active votes. Peltola won 51.48% of the latter and 48.40% of the former. Neither percentage uses every ballot submitted.

## What the other rankings say

Imagine a voter who wrote **Palin → Begich → Peltola**. Their vote stayed with Palin through the final. They preferred Begich to Peltola, yet the official count never used that comparison. That is the [blue example](exhaustion.md#blue) at scale.

[Graham-Squire and McCune, Table 1](https://arxiv.org/pdf/2209.04764#page=2) set write-ins aside and group rankings listing two names with those putting the third last. A listed name ranks ahead of an omission. Two omitted names tie. The authors describe uncertainty in matching the official handling of some marks. The other two matchups are **reconstructions**, not official election rounds.

| Matchup | Prefer first | Prefer second | Neither ahead |
| --- | ---: | ---: | ---: |
| Peltola vs Palin | 91,266 | 86,026 | 11,290 |
| Begich vs Peltola | 87,859 | 79,451 | 21,272 |
| Begich vs Palin | 101,217 | 63,618 | 23,747 |

For example, 53,810 Begich-first voters plus 34,049 who put Palin ahead of Begich and Begich ahead of Peltola make 87,859. Peltola's 75,799 plus 3,652 Palin-first voters who preferred her to Begich make 79,451.

**Ranked Robin would elect Begich** on this profile. He wins every matchup, making him the Condorcet winner. His elimination illustrates *center squeeze*. It describes a pattern of support, without locating him on a political spectrum. See [how the same result arises on nine simple ballots](name.md).

[Clelland’s analysis](clelland.md) identifies 81,456 second choices for Begich. Those ballots stayed active for the two finalists. They are separate from the 11,290 Begich-first ballots that stopped transferring.

## Did a losing candidate change who won?

Remove Palin and preserve every voter's order of the other two names. Begich wins 87,859–79,451. With Palin present, Peltola wins. That is a **spoiler effect** under this fixed-ranking test. [FairVote uses a narrower definition](fairvote.md) tied to splitting a majority bloc. A real campaign with different candidates might have changed turnout or preferences.

A related incentive is visible here. If 5,164 voters who preferred Palin to Begich to Peltola had instead put Begich first and Palin second, Begich would have 58,974 first votes, Palin 53,809 and Peltola 75,799. Palin would drop out and those voters' second choice would beat their last choice. This is a possible incentive to compromise. It does not establish how anyone actually voted or what they could have predicted.

## How common is this?

[Graham-Squire and McCune](https://arxiv.org/pdf/2301.12075#page=12) studied 182 U.S. contests without an initial majority. Of the 181 with a head-to-head winner, instant runoff missed that winner in **two**, Alaska and [Burlington](reversals.md). Most of the time the results agreed. The same paper found [**95 of 182** winners](majoritarian-failure.md) short of a majority of the original count under its definition. These measure very different shortcomings.

Do not mix this race with the [November 2022 general election](https://www.elections.alaska.gov/results/22GENR/US%20REP.pdf). For teaching, the [Equal Vote walkthrough](https://realrcv.equal.vote/?/alaska22) illustrates the mechanism on a reduced scale. The calculations here use the full aggregate profile. Try [changing the scores for STAR](alternatives.md) or [raising the winner on some ballots](reversals.md).
