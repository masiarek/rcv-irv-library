# Can a three-rank limit change the winner?

Yes. A voter can fill every space correctly and still have a fourth preference that would change the result. A ranking cap hides how often that happens.

A **truncated** ballot lists only part of the field. In [RCV-IRV](https://masiarek.github.io/star-voting-library/06_Other/RCV_IRV/concepts/RCV-IRV-confusing-name.html), a short list can keep counting as long as a usable name remains. **Exhaustion** is the later event when no usable choice remains. A ballot can be short from the start and never exhaust.

A **ranking limit** (also called *ballot length*) is the number of places the form gives you. A rule against sharing a rank is a separate restriction. The two together mean five columns can hold at most five names. [Compare nine candidates on two forms](alternatives.md).

## Are the blue and yellow boxes the same?

**No.** Use the final tally to tell them apart. In the [blue example](exhaustion.md#blue), the ballot adds one vote to the runner-up. Its backups never receive a transfer. In the [yellow example](exhaustion.md#yellow), every ranked name is out and the ballot adds nothing to either final total. Both voters used every available space. Only yellow exhausted.

Use **“exhausted after using all available ranks”** when that is all the records show. Use **“ranking-limit exhaustion”** when the limit prevented an additional choice the voter wanted to make. A full row of marks alone cannot establish intent.

## Choice, constraint or both?

- **Voluntary truncation.** The form has room, and the voter chooses to stop. Listing just one candidate is often called bullet voting.
- **Involuntary truncation.** The voter would list another candidate if the form allowed it. Seeing all the available slots filled shows the cap was reached. It does not establish what else that voter wanted.
- **Strategic truncation.** A voter deliberately withholds lower names to change the outcome. In ordinary single-winner instant runoff with fixed rules, deleting a suffix cannot help an earlier choice. The ballots act identically until those earlier choices are gone. Reordering the top names in response to a cap is a different strategy.

Withholding a suffix also differs from [staying home](paradoxes.md). Staying home changes the first count.

## Can three ranks run out with four candidates?

**No, if each voter lists three different candidates correctly and the count ends with two or more still in.** Each voter leaves out just one name. At least one finalist must be on every ballot. With five candidates and three ranks, a voter can leave out both finalists.

Here are ten invented ballots. The candidates are Ann, Bob, Cal and Don. Read each row from left to right.

| Voter | First | Second | Third |
| ---: | --- | --- | --- |
| 1 | Ann | Bob | Cal |
| 2 | Ann | Cal | Don |
| 3 | Ann | Don | Cal |
| 4 | Bob | Ann | Don |
| 5 | Bob | Don | Cal |
| 6 | Cal | Ann | Bob |
| 7 | Cal | Bob | Ann |
| 8 | Cal | Don | Ann |
| 9 | Don | Bob | Cal |
| 10 | Don | Cal | Ann |

**Round 1** gives Ann 3, Bob 2, Cal 3 and Don 2. Six votes would win. Bob and Don tie for last. Remove either and the next round also has a tie for last. We can check every path without guessing the election's tie rule.

| First out | Round 2 | Next out | Final | Exhausted |
| --- | --- | --- | --- | ---: |
| Bob | Ann 4, Cal 3, Don 3 | Cal | Ann 6, Don 4 | 0 |
| Bob | Ann 4, Cal 3, Don 3 | Don | Cal 6, Ann 4 | 0 |
| Don | Ann 3, Bob 3, Cal 4 | Ann | Cal 6, Bob 4 | 0 |
| Don | Ann 3, Bob 3, Cal 4 | Bob | Cal 6, Ann 4 | 0 |

Take voter 7 in the first row of results. When Cal leaves, Bob is already out. The ballot goes straight to Ann. **Tie rules can change the winner even though every ballot stays active.** Three paths to Cal and one to Ann are possibilities, not probabilities.

## Twenty-five voters and one missing column

This is an invented count. Five candidates compete. Every voter fills three spaces. We also know two voters wanted Ben fourth. No other voter changes a mark.

| Voters | First | Second | Third | Extra choice if allowed |
| ---: | --- | --- | --- | --- |
| 9 | Ava | Ben | Cam | — |
| 7 | Ben | Cam | Ava | — |
| 3 | Cam | Ava | Ben | — |
| 2 | Cam | Dee | Eli | Ben |
| 3 | Dee | Ben | Ava | — |
| 1 | Eli | Ben | Ava | — |

1. Eli transfers one vote to Ben, bringing Ben to eight.
2. Dee transfers three to Ben. Ben has 11, Ava 9 and Cam 5.
3. Cam leaves. Three voters move to Ava. The other two listed Dee and Eli, who have already gone.

| Form | Ava | Ben | Inactive | Winner |
| --- | ---: | ---: | ---: | --- |
| Three ranks | 12 | 11 | 2 | Ava |
| Fourth rank available | 12 | 13 | 0 | Ben |

<!-- limit -->

Here the lost preference is known by construction. In a real count with the same margin, the two voters could prefer Ava, split their support, favor Ben or decline to choose. Even an exhaustion total larger than the margin **does not prove a reversal**.

## What a shorter ballot costs

A cap of three on a five-name form leaves two people unranked. A voter can name a third choice they know is unlikely to survive, or reserve that space for a candidate more likely to reach the final. The design can force that decision before any count begins.

My preference is to give people room to rank the whole field and let them stop when they run out of preferences. More columns can make a wide grid harder to read. Test the layout with voters. Publish how many active ballots later exhausted after filling every space, separately from shorter lists and mark errors. That would measure how often the cap *could* have mattered.

## How often does it matter?

[FairVote reports](fairvote.md#how-often-do-voters-run-out-of-ranks) an average of **2.1% inactive due to the ranking limit** in its multi-round sample. That counts ballots. To study changes of **winner**, researchers start with longer ballots and rerun the count with some ranks removed.

[Tomlinson, Ugander and Kleinberg, *Ballot Length in Instant Runoff Voting*](https://arxiv.org/abs/2207.08958) show that with *k* candidates, varying the length of fixed rankings can yield as many as *k* − 1 different winners. The last column cannot change a two-person final when every voter has already ranked all but one name. In their separate sample of 168 elections, about one quarter had a change of winner somewhere across the tested lengths, which include a single first choice. That finding covers many possible limits. The next study asks specifically about three ranks.

[Kilgour, Grégoire and Foley](https://link.springer.com/article/10.1007/s11127-019-00723-2) simulated four-, five- and six-candidate contests. Their models show that even modest truncation can change winners. Simulations test what can happen under specified assumptions.

[Dickerson, Martin and McCune, Table 4](https://arxiv.org/pdf/2306.05966#page=8) shortened recorded rankings without changing their order. With a three-rank cap, the winner matched the unrestricted count in **96.8% of 1,073 eligible comparisons**. With four ranks, agreement was **98.9% of 926**. The denominators differ because some fields are too small for a particular cap to matter.

The wider dataset of 1,171 contests required more than one round and allowed at least as many ranks as candidates minus one. It includes Scottish multi-seat elections analyzed as single-winner counts. These percentages measure changes of **winner**, not the share of exhausted ballots. They cannot measure how people would rewrite their top choices if the rules changed. See the [authors’ calculation code](https://github.com/martinerin/TruncatedVoting).

Compare the [yellow ballot](exhaustion.md#yellow) where adding a rank changes the tally but leaves the winner in place.
