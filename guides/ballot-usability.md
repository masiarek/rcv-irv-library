# What makes a ballot harder to mark?

Most respondents in [Alaska’s August 2022 survey](vote-splitting.md) found ranking easy. A voter who knows exactly whom they like can still put a mark in the wrong column. The design determines which slips matter.

On many U.S. [RCV-IRV](https://masiarek.github.io/star-voting-library/06_Other/RCV_IRV/concepts/RCV-IRV-confusing-name.html) ballots for instant runoff voting, you check **both rows and columns**. Each candidate gets at most one rank, and each rank goes to at most one candidate. On STAR Voting and Ranked Robin ballots, different candidates can share a column.

## What does the voter have to keep track of?

Imagine that Ava and Ben are your joint favorites. You prefer both to Cam. You leave Dee blank.

| Ballot | How you could mark it | What to check |
| --- | --- | --- |
| [RCV-IRV with strict ranks](https://www.elections.alaska.gov/RCV.php/) | Ava 1st, Ben 2nd, Cam 3rd | You have to break the tie to list both. Check each row and each rank. Start at 1 and use consecutive ranks to avoid gaps. |
| [Ranked Robin (RR)](https://www.equal.vote/ranked_robin/) | Ava and Ben both 1st, Cam 2nd | Each candidate gets at most one rank. You still order the groups. Blank names come after all ranked names. |
| [STAR Voting](https://www.starvoting.org/voters_guide) | Ava and Ben both 5 stars, Cam 3 stars | Each candidate gets at most one score. You choose the strength of support on a 0–5 scale. A blank counts as zero. |

**Marking two candidates in the same column** can be an overvote on the first ballot and a completely valid expression of equal support on the other two. Marking two columns for the **same candidate** is a different mistake on all three forms.

## Can I skip a rank?

**Stopping and skipping are different.** If you rank only Ava, you have stopped. Where partial rankings are allowed, that is a valid choice. If you put Ava first and Ben fourth with nothing in between, you have skipped two ranks.

Assume Ava leaves while Ben is still in the race. [Alaska](https://www.elections.alaska.gov/RCV.php/) moves past one blank rank but stops at two consecutive blanks. [Portland, Oregon](https://www.portland.gov/vote/ranked-choice-voting-rcv/learn-more-about-rcv) moves Ben up across either gap. In both places, the vote for Ava counted first.

| What you mark | Alaska | Portland mayoral election |
| --- | --- | --- |
| Ava 1st, then stop | No backup | No backup |
| Ava 1st, Ben 3rd | Transfer to Ben | Transfer to Ben |
| Ava 1st, Ben 4th | No transfer past two blanks | Transfer to Ben |

In [Ranked Robin](https://masiarek.github.io/star-voting-library/05_Ranked_Robin/01_Learn/rr_blank_means_last.html), Ava first and Ben fourth still puts Ava above Ben. The distance between ranks carries no weight. In STAR, giving Ava 5 stars and Ben 2 is valid. You can leave 3 and 4 unused. The two scores contribute different amounts to the score totals.

## How much extra mental effort is there?

**Cognitive load** means the mental effort a task takes. On a strict ranking grid, even an easy decision can mean keeping track of which positions you have already used. Try changing your mind on three otherwise identical ballots.

Suppose you prefer **Ava over Ben over Cam**. Now you want to add Dee between Ava and Ben.

- **On either ranked form**, if you used ranks 1, 2 and 3, Ben and Cam each need to move down a place to make room. Ranked Robin helps when you want a tie. It still takes work to insert a distinct rank.
- **On STAR**, if you gave Ava 5 stars, Ben 3 and Cam 1, give Dee 4. The other marks can stay. If you gave Ava 5 and Ben 4, there is no score between them. You would need to reconsider at least one score.

The grid matters too. [Stewart, Kortum and Byrne](https://journals.sagepub.com/doi/10.1177/21695067231192592) found that changing the layout of a paper ranking task affected completion time and errors, even though participants gave the formats similar usability ratings.

## How often do mistakes cost a vote?

[Pettigrew and Radley](https://link.springer.com/article/10.1007/s11109-025-10028-4) found an average of **4.8%** of vote attempts with at least one unusual mark across 165 ranked races. About **2.0%** had a skipped rank. Skips are included in the 4.8%. Roughly nine in ten attempts with an unusual mark still counted in the final round.

In six election events with ranked and non-ranked contests on the same ballots, the researchers reported average rejection rates of **0.35%** in the first ranked round and **0.04%** in non-ranked races. That comparison does not give us error rates for STAR or Ranked Robin. [See how rejections are counted](marks.md).

A [Czech ballot experiment](https://link.springer.com/article/10.1007/s11127-025-01361-7) found more errors with mandatory full ranking than with rating candidates. Allowing incomplete rankings when rechecking the ballots more than halved the invalid rate. [A U.S. experiment](https://www.cogitatiopress.com/politicsandgovernance/article/view/3938) also found that more violations of instructions need not mean more entirely unusable votes.

I found no direct three-way study establishing which of these exact ballots takes the most mental effort. The concrete advantage of Ranked Robin and STAR is that an honest tie is easy to record. The [vote-splitting problem](vote-splitting.md) is separate. It can arise on perfectly completed ballots.
