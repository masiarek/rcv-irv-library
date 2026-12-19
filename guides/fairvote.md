# Which FairVote claims hold up?

Losing your first choice doesn’t guarantee a vote for your second. A winner can earn a majority of the votes still active and fall short of half the original total. Even with complete rankings, the count can eliminate a candidate who would beat every rival head-to-head.

These are checks of specific statements about single-winner [RCV-IRV](https://masiarek.github.io/star-voting-library/06_Other/RCV_IRV/concepts/RCV-IRV-confusing-name.html). FairVote's short explanations and its detailed research sometimes say different things. The verdicts below apply to the claims as identified.

## Is ranking easy?

[FairVote has a point](https://fairvote.org/new-poll-shows-alaskans-understand-ranked-choice-voting/). In [Alaska’s August 2022 survey, page 21](https://mckinleyresearch.com/wp-content/uploads/2023/04/MRG-Alaska-Voter-Perceptions-Report-Mar2023.pdf#page=21), **85%** said marking the ballot was very or somewhat simple. A voter can rank everyone correctly and still see [a split in first choices eliminate the compromise candidate](vote-splitting.md).

For other organizations’ wording, see [Utah Ranked Choice Voting](utah.md) and [Better Ballot North Carolina](misconceptions.md#does-everyone-get-to-vote-again).

## Does my next choice get my vote?

**False as an unconditional promise.** In the opening answer about how counting works, [FairVote’s FAQ](https://fairvote.org/ranked-choice-voting-faq/) says that when your first choice has no chance, “your vote counts for your next choice.” That leaves out two conditions. The count must continue, and a usable choice must remain.

- Write **Cam → Dee → Ava**. Dee leaves before Cam. If Ava is still in when Cam goes out, your third choice gets your vote.
- Write **Cam → Dee → Eli**. If Dee and Eli have already left, your ballot has nowhere to go. You used every space on a three-rank form.
- Write **Ben → Cam → Ava**. Ben loses the final to Ava. Your vote counted for Ben. There is no further round.

[Check the four rounds](exhaustion.md). A precise voter instruction would fit in two sentences.

> If your candidate is eliminated and counting continues, your vote moves to the highest valid choice on your ballot still in the race. If none remains, your ballot stops counting in that contest.

The FAQ also says a second choice can count **only if** the first is eliminated. For valid, distinct rankings in this example that condition is correct. It tells us when a transfer is possible. It cannot guarantee one.

## Does ranking more people guarantee a final vote?

**False if read as a guarantee.** [FairVote’s candidate guide](https://fairvote.org/report/ranked-choice-voting-candidate-strategy-guide/) tells candidates that ranking more people ensures the vote matters in the final outcome. An early vote can matter by determining who is eliminated. That is different from having a vote *between the finalists*. On the three-rank form above, adding both Dee and Eli to Cam still leaves the final blank.

## How often do voters run out of ranks?

[FairVote’s research page](https://fairvote.org/resources/data-on-rcv/) explicitly identifies ranking limits as a cause of inactivity. For U.S. single-winner elections from 2004 through 2024, it reports the average share of ballots that became inactive for each reason.

| Races with full ballot data | Shorter lists | All available ranks used | Ballot error |
| --- | ---: | ---: | ---: |
| 400 races with at least three candidates, including single-round wins | 4.5% | 1.2% | 0.06% |
| More than 200 races requiring multiple rounds | 7.7% | 2.1% | 0.1% |

FairVote calls the first category *voluntary abstention* and the second *ranking limit*. Both require that all ranked candidates have left. The **2.1%** is the reported average for multi-round races. It does not measure how often the winner changed or how many voters wanted a fourth choice.

**My concern is what the labels imply.** A person who stopped after two names may have meant to abstain, misunderstood the form or run out of information. A person who used every space might have stopped there anyway. Record how many spaces were used. Ask voters separately what they wanted to do.

[Try adding a fourth rank](truncation.md#twenty-five-voters-and-one-missing-column) to see why the same two inactive ballots can lead to different conclusions.

## Does the winner have a majority?

**[The denominator matters](majority.md).** [The FAQ’s majority section](https://fairvote.org/ranked-choice-voting-faq/) acknowledges that a winner can finish below half the original votes. In [Maine’s 2018 Second District](maine.md), Jared Golden had **50.62% of final active votes** and **49.18% of initial active votes**. Calling the first number a majority is accurate. Substituting the second denominator would make it false.

The same section refers to the winner's “strongest opponent.” If that means the other finalist, the comparison holds in an untied two-person final. If it means the rival most likely to beat the winner head-to-head, the claim fails. In [Alaska’s 2022 special election](alaska.md), Peltola beat Palin in the final. Begich, eliminated earlier, beat Peltola **87,859 to 79,451** in a reconstruction of their direct matchup.

## Can a losing candidate change the winner?

**Yes.** The [candidate guide](https://fairvote.org/report/ranked-choice-voting-candidate-strategy-guide/) dismisses concerns about spoilers. In [this nine-voter example](name.md), Ben wins. Remove Ava, who lost, leaving everyone's other preferences unchanged. Cam beats Ben **6–3**. Every voter had ranked everyone. Reducing ballot errors or printing more columns could never fix this example.

[FairVote defines a spoiler more narrowly](https://fairvote.org/defining-the-spoiler-effect/), around splitting a majority bloc. There is real protection when more than half the voters rank every member of their group above everyone outside it. Their votes can stay within the group until one member wins. In our example, the four Ava voters prefer Cam to Ben, while the two Cam voters prefer Ben to Ava. They do not form such a bloc. Name the test before declaring the problem solved.

## Is it safe to add a backup?

**Yes, for the specific purpose of protecting the unchanged first choice.** The guide gets this right. Adding valid lower choices cannot divert your vote while your favorite is still in. That protection is called *later-no-harm*. A different question is whether putting your favorite first always produces the best result available to you. [Alaska provides a counterexample](alaska.md). [Raising a winner can also make that candidate lose](reversals.md).

## What I would change

I would keep ranked ballots, allow equal ranks and publish the complete head-to-head table for each race. If one candidate beats every rival, I would elect that candidate. [Ranked Robin](alternatives.md) does that and lets readers add the totals locally. [Cycles](pairs.md) still need a published rule.

The first reporting improvement is simpler. Print the winner's vote count beside **both** denominators and show at which transfer each ballot became inactive. Even a reader who favors instant runoff should be able to tell the difference between an unused backup, a missing preference and a vote that counted for the losing finalist.

For the same scrutiny of claims made by critics, see [the video review](claims.md) and [the sevenfold error claim](marks.md).
