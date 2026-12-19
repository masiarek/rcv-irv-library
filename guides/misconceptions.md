# Seven claims about instant runoff voting

**Ranking can be easy and the counting rule can still surprise you.** The clearest way to test a promise is to follow one ballot or change one feature of an election at a time.

This guide checks claims about [RCV-IRV](https://masiarek.github.io/star-voting-library/06_Other/RCV_IRV/concepts/RCV-IRV-confusing-name.html), the single-winner instant runoff method. Several organizations use RCV as shorthand for that rule. [The broader family](name.md) includes other ways to count rankings. The summaries below paraphrase common claims. For specific wording, see [FairVote](fairvote.md) and [Utah Ranked Choice Voting](utah.md).

## Does everyone get to vote again?

A presentation from [Better Ballot North Carolina](https://www.betterballotnc.org/) on one person, one vote says “EVERYONE gets to vote again.” Its point about one vote per round is worth keeping. But there is only **one ballot**, and some ballots run out of choices.

Consider three people when Cam is eliminated and Ava and Ben are left.

| Ranking | Before | Final |
| --- | --- | --- |
| Ava → Ben | Ava | Stays with Ava |
| Cam → Ben | Cam | Transfers to Ben |
| Cam alone | Cam | No remaining choice |

Each active ballot contributes one vote. Nobody gets an extra vote for transferring. The third voter cannot come back and mark another choice. A voter can also [fill every allowed rank correctly](exhaustion.md#yellow) and have no finalist left. [Watch three ballots stop in the Post-it election](post-its.md).

## Which promises hold up?

| Claim | What a voter can rely on |
| --- | --- |
| **1. My second choice counts if my favorite loses.** | Only if counting continues and the second choice is still eligible. A favorite who loses the final keeps the vote until the end. [Follow that ballot](exhaustion.md#blue). |
| **2. I can always vote my conscience safely.** | Adding a valid backup below a favorite is safe for that favorite. Moving the favorite up can [change the winner in the wrong direction](reversals.md). Strategic opportunities can be hard to predict. |
| **3. No vote is wasted.** | “Wasted” has no single meaning. Ask whether the ballot affected an earlier round, counted in the final or expressed a preference that never came into play. [Compare four voters](exhaustion.md). |
| **4. Ranking is as easy as 1, 2, 3.** | Many people find it easy. In an Alaska survey 85% did. Rules for gaps, equal ranks and repeated marks still matter. [Compare ballots](ballot-usability.md). |
| **5. The winner has majority support.** | An untied two-person final gives the winner a majority of votes still active. That can be [less than half of the initial count](majority.md). |
| **6. Instant runoff prevents polarization.** | Asking rivals’ voters for backup support may reward [more civil campaigning](https://illinoislawreview.org/print/vol-2024-no-5/beyond-the-spoiler-effect/). That is different from electing a compromise candidate. [Center squeeze](center-squeeze.md) can eliminate one. |
| **7. Instant runoff ends two-party dominance.** | The rule alone guarantees no particular party balance. [Australia’s 2022 House results](https://results.aec.gov.au/27966/website/HouseDefault-27966.htm) gave Labor 77 seats and the Coalition 58, together 135 of 151. Other candidates won 16. |

## What about spoilers?

A common additional promise is that a losing candidate can never change the winner. [Eleven fully ranked ballots](vote-splitting.md) show why that claim fails and why a narrower claim about consolidating a majority bloc can still make sense.

A single counterexample settles a universal promise. Frequency needs a different kind of evidence. [Graham-Squire and McCune’s 182-election study](majoritarian-failure.md) found the majority shortfall much more often than the spoiler or monotonicity problems.
