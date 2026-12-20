# Where did my second choice go?

Your ballot can count for three rounds and have no say between the finalists. It can also count all the way to the end while your second choice never receives your vote.

In [RCV-IRV](https://masiarek.github.io/star-voting-library/06_Other/RCV_IRV/concepts/RCV-IRV-confusing-name.html), the instant runoff version of ranked choice voting, each ballot supports **one candidate at a time**. If that candidate leaves and counting continues, look for the next valid choice still in the race. Keep looking past candidates who are already out. If no usable name remains, the ballot is **exhausted** in that contest.

[Change one ballot](#change-one-ballot) · [Follow the 20 Post-its in Equal Vote’s video](post-its.md) · [Check the majority threshold](majority.md)

Watch the [original four-color video](https://youtu.be/Vte4nly_Neg) and the [five-color follow-up](post-it-follow-up.md#watch). Predict which votes reach the final.

## One ballot, two endings

Imagine you rank Cam first and Dee second. Eli goes out, then Dee, then Cam. Ava and Ben remain. Your third mark makes all the difference.

| Your ranking | When Cam leaves |
| --- | --- |
| Cam → Dee → **Eli** | Both backups are out. Your ballot becomes inactive. |
| Cam → Dee → **Ava** | Skip Dee. Your ballot transfers to Ava. |

**An eliminated second choice alone does not exhaust a ballot.** That missing condition changes the meaning of many short explanations. Even a transfer straight to fourth place is possible if second and third have both left.

## Change one ballot

Following the Post-its? [Try Blue → Pink → Gold and add Purple fourth](post-it-follow-up.md#change-one-ballot).

Keep 17 ballots fixed. On the remaining ballot, put Cam first and Dee second. In every replay Eli leaves first, then Dee, then Cam. Switch from **Eli third** to **Add Ava fourth** and watch the fourth round.

<!-- ballot-paths -->

With three spaces, the voter can fill the form and still miss both finalists. A fourth space lets this voter keep the same first three choices and reach Ava. Ranking Ben fifth leaves this result unchanged. The [red example](#red) shows the other 17 ballots.

## Four ballots to follow

Each example starts a separate, invented election with 18 voters, five candidates and three spaces. Everyone fills all three correctly except the green voter, who deliberately lists one. Count the highest remaining name, remove one last-place candidate at a time and stop when someone has more than half the active votes. No elimination needs a tiebreaker.

[Red · Both backups are out](#red) · [Blue · A losing finalist](#blue) · [Yellow · A limit of three](#yellow) · [Green · One name](#green)

<a id="red"></a>

### Red · Both backups were eliminated first

One voter lists **Cam → Dee → Eli**. Eli leaves with one vote. Dee leaves with two. The ballot still counts for Cam. Now Cam leaves with four votes. Three of those votes move to Ava. Our voter has nowhere left to go.

**Ava wins 9–8.** One ballot counted in rounds one through three and then exhausted. Ava has 9 of the 17 active votes, exactly half of the 18 that started. Change just the third name on this ballot to Ava and the result becomes 10–8 with all 18 active.

<!-- trace red -->

<a id="blue"></a>

### Blue · A losing finalist with unused backups

Follow one **Ben → Cam → Ava** ballot. Ben stays in the race and loses 8–10. Cam never gets this voter's support in a round, even though the voter preferred Cam to Ava.

The ballot **counts for Ben in the final**. Calling it exhausted would understate Ben's support. The real criticism is that the method never asks this voter who should win between Cam and Ava. [Counting every pair](alternatives.md) would use that preference.

<!-- trace blue -->

<a id="yellow"></a>

### Yellow · All three spaces used

A voter lists **Eli → Dee → Cam** and would have put Ben fourth if the ballot allowed it. The vote transfers twice, first to Dee and then to Cam. When Cam goes out, all three names have been used. Ava wins 10–7 with one inactive ballot. Add Ben fourth and the same count ends 10–8.

Here the voter wanted another rank. We know that because we invented the example. A real ballot with three marks cannot tell us that by itself.

<!-- trace yellow -->

<a id="green"></a>

### Green · One name by choice

This voter wants to support **only Eli**. Eli goes out first. The ballot counts once and then becomes inactive. Ava wins 10–7. A one-name ballot for a finalist would have stayed active.

<!-- trace green -->

## Can a complete ballot exhaust?

**Every space filled? Yes, if there are fewer spaces than candidates.** In red and yellow the voter followed every instruction. Yellow describes a limit on expression. Red describes the order in which backups disappeared. The two can overlap, so adding their totals can double-count ballots.

**Every candidate ranked correctly? No, under the rule above.** As long as a candidate remains, the ballot contains a highest remaining name. Lower rankings may still never receive an allocation. A short ballot can also stay active to the end, as blue shows.

**Are blue and yellow the same?** No. Blue adds one vote to the losing finalist. Yellow adds none to either finalist. [See all four ways to settle a tie with ten voters](truncation.md) and why three full ranks cannot run out in a four-candidate race before a two-person final.

## Which number belongs in a report?

Ask two questions separately.

1. **Did this ballot support a finalist?** In blue, Ben’s eight votes include this voter. In red, the highlighted ballot contributes to neither finalist. Only the latter drops out of the final denominator.
2. **Did every ranking become an active vote?** In blue, Cam never received this voter’s backing. A head-to-head comparison of Cam against Ava can use that preference. One ballot can have several unused rankings while still counting in every round.

In the [nine-ballot example](https://masiarek.github.io/election-search/spatial.html#a-small-example-of-center-squeeze), B beats both rivals head-to-head and leaves first. All nine ballots count in the final. **Center squeeze can happen with zero exhaustion.** [BetterVoting · BV2317](https://bettervoting.com/322jt2/results) · [Full tabulation](https://github.com/masiarek/election-search/blob/main/docs/cases_tabulated/bv2317_322jt2_tabulated.txt)

**Could the exhausted ballots have changed the result?** In red, a vote for Ben would tie the final at 9–9. A vote for Ava makes it 10–8. Even if more ballots exhausted than the margin of victory, the number alone cannot tell us who would have won. We need to specify the missing choices and whether the same two finalists would have survived.

[See the ballot diagram and the STAR comparison](https://masiarek.github.io/star-voting-library/06_Other/RCV_IRV/concepts/exhausted_ballots_301.html) · [How to read a round report](reports.md)

## Was a vote wasted?

A voter who wanted no further choice may welcome the green outcome for their own ballot. A voter blocked by the limit may object to yellow. For the blue voter, the question is whether a different count should have considered Cam against Ava. The word “wasted” hides these separate judgments.

A losing vote in a choose-one election still appears in the only tally. An exhausted ballot in an instant runoff appears in earlier tallies and drops out of the final denominator. Both voters can lose, but only one count has a transfer stage. Compare [RCV123’s defense](https://www.rcv123.org/ranked-choice-voting-pros-cons#con8) and [STAR advocates’ critique](https://www.starvoting.org/wasted_votes). Neither perspective can establish a voter's intent from a blank space.

For a ballot with an unusual mark, use the [decision chart](intent.md) and [local counting rules](rules.md). For actual totals, see [Maine](maine.md) and [Alaska](alaska.md). The [U.S. Election Assistance Commission glossary](https://www.eac.gov/sites/default/files/glossary_files/Glossary_of_Election_Terms_EAC.pdf) defines exhaustion in terms of valid rankings for continuing options.
