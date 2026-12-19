# Ranking can be easy. Can the vote still split?

Yes. You can find it easy to put three names in order, fill out every rank correctly and still see your compromise candidate eliminated before your vote can reach them.

[FairVote makes a good point about ease of use](https://fairvote.org/new-poll-shows-alaskans-understand-ranked-choice-voting/). In an [Alaska survey after the August 2022 election, page 21](https://mckinleyresearch.com/wp-content/uploads/2023/04/MRG-Alaska-Voter-Perceptions-Report-Mar2023.pdf#page=21), 57% of respondents said filling out the ballot was very simple and 28% said somewhat simple. That makes **85%**. The survey asked how easy it was to mark the ballot. The election results raise a different question.

**Which preferences decide who stays in the race?** In [RCV-IRV](https://masiarek.github.io/star-voting-library/06_Other/RCV_IRV/concepts/RCV-IRV-confusing-name.html), or instant runoff voting, each ballot supports its highest remaining choice. A candidate can have enough support to beat every rival and still finish last in first choices.

## Eleven voters, three candidates

Picture Purple on one side, Yellow on the other and Green in the middle. Everyone ranks all three. All 11 ballots stay active to the end.

| Voters | First | Second | Third |
| ---: | --- | --- | --- |
| 5 | Purple | Green | Yellow |
| 2 | Green | Yellow | Purple |
| 4 | Yellow | Green | Purple |

<!-- eleven -->

**Choose-one plurality elects Purple.** With one vote each for their favorites, five choose Purple, four Yellow and two Green. Without Green, those two Green voters would choose Yellow. Yellow would beat Purple 6–5. Adding Green splits those six first choices.

**RCV-IRV elects Yellow.** Green has the fewest first choices. Both Green ballots transfer to Yellow. That repairs the split which let Purple win under plurality.

**A different split remains.** Seven voters prefer Green to Yellow. Five of them put Purple first and two put Green first. Purple stays until the final, so those five votes never transfer to Green. Once Green is out, there is no way back.

## What if Purple had stayed out?

Cross Purple off each row. Keep everyone’s order of Green and Yellow unchanged. Green now wins **7–4**. With Purple running, Yellow wins **6–5**. Purple lost but changed who won. That is a **spoiler effect** under the test of removing a losing candidate.

[FairVote uses a narrower definition](https://fairvote.org/defining-the-spoiler-effect/) focused on a majority bloc. If all seven voters put both Green and Purple above Yellow, their support could consolidate on the survivor. Here the two Green voters prefer Yellow to Purple. Calling all seven a unified bloc would miss that fact.

This is also **[center squeeze](center-squeeze.md)**. Green is the second choice of all nine voters who start elsewhere. That support arrives too late to keep Green in contention.

## How do Ranked Robin and STAR compare?

**[Ranked Robin](https://www.equal.vote/ranked_robin/) elects Green** on these rankings. Green beats Yellow 7–4 and Purple 6–5. A candidate who beats every opponent directly is called the **Condorcet winner**. These comparisons use the rankings the voters already supplied.

**[STAR Voting](alternatives.md) elects Green with these scores.** We need separate information about how many stars the voters give each candidate. Here is one possible set consistent with every ranking above.

| Voters | Purple | Green | Yellow |
| ---: | ---: | ---: | ---: |
| 5 | 5 stars | 3 stars | 0 stars |
| 2 | 0 stars | 5 stars | 4 stars |
| 4 | 0 stars | 2 stars | 5 stars |
| Total | 25 | 33 | 28 |

Green and Yellow have the most stars. The automatic runoff counts a vote for whichever finalist each voter scored higher. Green wins **7–4**.

That result depends on the scores. Suppose the five Purple voters give Green one star apiece instead of three. Everyone's ranking is unchanged. Green falls from 33 to 23 stars. Yellow and Purple advance, and Yellow wins 6–5. Ranked Robin still elects Green.

## Does honest voting always pay?

No single example can establish that guarantee. In this example, the original Purple voters like Green better than Yellow. If two of them swap their top two ranks, Purple falls to three first choices while Green and Yellow have four each. Purple goes out and Green wins 7–4. Those two voters get a result they prefer by putting their second choice first.

The STAR example also permits a strategic change. Suppose three Yellow voters who prefer Green to Purple give Yellow 5, Purple 2 and Green 0. Purple now has 31 stars, Yellow 28 and Green 27. Yellow beats Purple 6–5. Those voters get their favorite by reversing their lower preferences. These exercises establish a possibility, without telling us how often voters could anticipate it.

## What I take from this

I would keep the ranked ballot and let voters express ties. I favor comparing every pair because I want a candidate who beats each rival to win whenever one exists. [Cycles](pairs.md) still need a rule. The [ballot design](ballot-usability.md) deserves its own usability test.

For an actual election, see [Alaska’s special election](alaska.md) and [what Clelland could infer about STAR and Approval](clelland.md).
