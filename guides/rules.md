# What happens in each round?

The hard part is knowing which preferences are still usable. A candidate printed second can be the first vote counted, the third name can receive a transfer directly, and a fourth name can stay unused.

In the single-winner [RCV-IRV](https://masiarek.github.io/star-voting-library/06_Other/RCV_IRV/concepts/RCV-IRV-confusing-name.html) examples here, election workers could use a pile for each candidate. Here is the hand count.

1. Put each ballot in the pile for its highest valid choice still running. Set aside and record ballots without one.
2. Count each pile. If anyone has more than half of the active total, stop. Otherwise identify the smallest pile. Apply the published tie rule if necessary.
3. Remove that candidate. Look through **all the ballots in that pile**, including transfers from earlier rounds. Move each to the next valid continuing choice, or record why it cannot move.
4. Recount the active piles. Check that active and inactive ballots together still account for the starting total. Repeat the majority check.

“First choice” is a position on a ballot. “First round” is a stage of the count. A ballot can support its first choice for several rounds. A ballot reaching its third choice in round two has still cast only one vote in that round. [Follow four examples](exhaustion.md) or [count 20 Post-its with the video](post-its.md).

## The local rules can change a transfer

Suppose Cam has just been eliminated. Ava and Ben are still running. A dash means an empty space. The examples below compare possible policies. No one jurisdiction necessarily uses all of them.

| Marks in order | Rule that stops the ballot | Rule that keeps it active |
| --- | --- | --- |
| Cam → Ava and Ben tied → Dee, with Dee still in | Stop at an overvote when reached | Skip that entire rank and go to Dee |
| Cam → — → Ben | Stop at any gap | Allow a single gap and go to Ben |
| Cam → — → — → Ben | Stop at two consecutive gaps | Ignore gaps and go to Ben |
| Cam → Cam → Ava | Stop at a repeated name when reached | Skip the repetition and go to Ava |

A repeated name and an overvote are different. In the repeat example, Cam never receives a second vote. A third overvote policy checks how many of the tied candidates are still running when the count reaches them. [RCTab’s user guide](https://rctab-docs.readthedocs.io/en/v2.0/tdp/user_guide.html) describes these configurable choices under the rules for overvotes, consecutive skips and multiple ranks.

## Who leaves and when does counting stop?

**Batch elimination** removes several candidates together under a specified rule. For instance, the smallest piles of one and two votes combined cannot catch a next pile of four, even if all three votes unite. Removing both at once can hide a transfer between them in a published report. It also changes the round numbers. [Maine](maine.md) is a real example.

**Stopping rules** determine whether the report ends with the first majority, runs down to two, or shows a further distribution for information. A published transfer can occur after the winner is already certain. Check the threshold, tie procedure, treatment of write-ins and whether officials ran a separate election-night count of first choices.

## Does only the final round matter?

[FairVote’s one-person, one-vote discussion](https://fairvote.org/how_ranked_choice_voting_survives_the_one_person_one_vote_challenge/) emphasizes who receives the ballot in the final comparison. That helps explain why transferring a ballot gives nobody two votes in the same round. But earlier votes decide which candidates reach that comparison. A ballot that eventually exhausts can still have affected the elimination order.

## What readers need to verify a count

Publish the applicable rules, candidate totals for each round, the transfer destinations, reasons for inactivity and the number of ballots still active. Show which round determined the winner. For each elimination, the departing votes should equal transfers to continuing candidates plus newly inactive ballots. A round summary alone cannot reconstruct all lower preferences.

See Gilbert and Hughes, [Ranked Choice Voting Technical Specifications, PDF pages 8–9 and 26](https://drive.google.com/file/d/1VAblJl7ryZC3mzRgwNSaXyiU09Iia-1Z/view), the [RCTab source](https://github.com/BrightSpots/rcv), and the [guide to checking local totals](audits.md).
