# An artificial majority? Ask which votes count

**A candidate can win 55% of the final vote with just 46.2% of the votes that started the count.** Both percentages can be correct. The illusion comes from hearing “a majority” and assuming everyone who voted in the contest is still in the total.

In [RCV-IRV](https://masiarek.github.io/star-voting-library/06_Other/RCV_IRV/concepts/RCV-IRV-confusing-name.html), or instant runoff voting, your vote goes to your highest-ranked candidate still in the race. If no valid choice remains, your ballot becomes **exhausted** for this contest. Its earlier votes still counted. It drops out of the total used to calculate the next majority.

[Watch 20 Post-its become 17 active votes](post-its.md) or try the numbers below.

## One winner, two percentages

Suppose 1,000 ballots count in round one. By the final, 160 have no remaining choice. Ana beats Bo **462–378**. The same 462 votes give Ana two different shares.

| What are we measuring? | Calculation | Ana’s share |
| --- | --- | ---: |
| Support among voters with a finalist left | 462 ÷ 840 | **55%** |
| Support among all who started the contest | 462 ÷ 1,000 | **46.2%** |

<!-- majority-demo -->

Ana would need **501 votes** for an original majority. With 840 active votes, that means 501 ÷ 840, about **59.64%**. Rounding that threshold to 60% is convenient, but changes the exact cutoff.

The shortcut for one election is **final share × fraction still active**. Here, 55% × 84% gives 46.2%. To estimate an average across elections, calculate the product for each contest first. Multiplying two averages can give a different answer.

## Where did those voters go?

- **A voter used every space.** On a three-rank ballot with five candidates, all three names can leave before the final. [Watch a correctly marked ballot exhaust](exhaustion.md#yellow). With four candidates and three distinct valid ranks, at least one of the final two must be listed.
- **A voter chose to stop early.** A person who ranks only one candidate may genuinely have no preference between the eventual finalists. The mark alone cannot tell us why they stopped.
- **A mark interrupted the ranking.** Depending on [local rules](rules.md), two names at one rank or a gap may block later marks. Election reports may list these separately from exhausted choices. [Check an actual report](reports.md).

A valid, strict ranking of **every candidate** always includes the finalists. Such a ballot can still have a backup that never receives a vote. If your first choice loses the final, your ballot counted all the way through. [Compare the two paths](exhaustion.md#blue).

## Does instant runoff pass the majority criterion?

**Yes.** The majority criterion asks whether a candidate with more than half the first choices must win. Such a candidate wins the first round. The criterion says nothing about the share a winner will obtain when nobody starts above half.

| Question | Answer under ordinary instant runoff |
| --- | --- |
| Does the winner have more than half of the votes still active in an untied, two-person final? | Yes. |
| Must the winner get more than half of the original valid votes? | No. In [Utah’s Cottonwood Heights race](utah.md), the winner fell seven votes short of that threshold. |
| Must the winner beat every rival head-to-head? | No. In the [nine-ballot election](name.md#same-nine-ballots-three-winners), all nine ballots count in the final and Ben wins. Five prefer Cam to Ben. |

**An inactive ballot tells us little about opposition to the winner.** To establish majority opposition, show how voters ranked a specific alternative. The nine-ballot example does exactly that. [See why FairVote’s phrase “strongest opponent” needs clarification](fairvote.md#does-the-winner-have-a-majority).

## How often does the gap matter?

Graham-Squire and McCune found **95 of 182** U.S. contests without an initial majority ended with the winner at or below half the original count. That is **52.2%**. A [different study of 96 multi-round races](https://mainepolicy.org/wp-content/uploads/RCV-Final-Booklet-.pdf#page=15) reported **61%**. Each percentage belongs to its own sample.

[Read the 182-election study guide](majoritarian-failure.md) for the link to ranking limits, both Alaska and San Francisco calculations, and the less frequent problems the researchers tested.

## What Oregon’s court required

In [*Sasinowski v. Legislative Assembly*, 372 Or 292, 298–299 (2024)](https://law.justia.com/cases/oregon/supreme-court/2024/s070879.html), the Oregon Supreme Court required changes to the caption and the “yes” statement for Legislative Referral 403. Voters needed enough context to understand that the majority refers to votes for candidates still active in the final round.

The court accepted the summary and the “no” statement. [Footnotes 6 and 7 of the opinion](https://ojd.contentdm.oclc.org/digital/api/collection/p17027coll3/id/11436/download#page=7) explain why the court did not require specific language about active votes or exhaustion. The ruling concerns the wording of that ballot title. Questions about [where votes are counted and how to audit them](audits.md) need separate evidence.

## A clearer way to explain the rule

> If your candidate is eliminated and counting continues, your vote moves to your highest-ranked remaining valid choice. If none remains, your ballot stops counting in this contest. In an untied final between two candidates, the winner has more than half of the votes still active and may have half or less of the votes counted at the start.

For results, publish the first-round total, the final active total, each finalist’s votes and the reasons ballots became inactive. Readers can then check both percentages.
