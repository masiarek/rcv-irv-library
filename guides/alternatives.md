# What if two candidates are equally good?

Imagine two equally good first choices and a third candidate you like less. Writing **Ava = Cam > Ben** says exactly that. I favor equal ranks because asking for a strict order here makes the voter invent a difference or leave someone out.

A typical U.S. [RCV-IRV](https://masiarek.github.io/star-voting-library/06_Other/RCV_IRV/concepts/RCV-IRV-confusing-name.html) form for instant runoff treats that tie as an overvote. [Ranked Robin](https://www.equal.vote/ranked_robin) accepts it. This ballot helps Ava against Ben and Cam against Ben. It takes no side between Ava and Cam.

## Nine candidates, five ranks

Compare two invented forms with the **same nine names**. On the left, the rule allows five different candidates. On the right, a STAR voter can give each name a score of zero to five stars. The five names on the left keep their order on the right. Francisco can now share Ben’s score.

| Candidate | Five-rank form | STAR score |
| --- | ---: | ---: |
| Abby | — | 0 stars |
| Ben | 5th | 1 star |
| Carmen | 3rd | 3 stars |
| DeAndre | 2nd | 4 stars |
| Eric | 4th | 2 stars |
| Francisco | — | 1 star |
| Graham | 1st | 5 stars |
| Hector | — | 0 stars |
| Irma | — | 0 stars |

If Francisco and Abby reach the final, the left ballot has run out of names. The right ballot favors Francisco by **one runoff vote**. The voter could not record that comparison on the left while keeping the other five names. If Abby and Irma advance, those two zeroes express **no preference between the finalists**.

The forms make different tradeoffs. The five-rank cap is a local choice. A full nine-rank form can distinguish nine levels. STAR has six levels, so a voter who wants nine distinct positions must give some candidates the same score. The five-rank form also forces a choice between Ben and Francisco if the voter wants to put both in fifth place. Equal ranks would let them share it.

[Clay Shentrup’s argument about simplicity](https://clayshentrup.medium.com/star-voting-is-simpler-than-irv-84b8990986f2) highlights width and repeated counting. On a grid, nine candidates with nine ranks give 81 possible bubbles. Five ranks give 45. Six STAR scores give 54. These are printed positions, not the number of marks a voter makes. Counting bubbles cannot tell us which task voters find easiest. See the [guide to ballot expressiveness](https://masiarek.github.io/star-voting-library/07_Concepts/scores_and_ranks/ballot_expressiveness_measured.html) and [evidence on ballot errors](marks.md).

## Equal scores in the automatic runoff

[STAR Voting](https://www.starvoting.org/voters_guide) means **Score Then Automatic Runoff**. Add the stars for each candidate. The two highest totals advance. Read the same ballots again and compare only those two scores. The finalist preferred on more ballots wins, subject to the published tie rule.

| Ava | Ben | Contribution to their runoff |
| ---: | ---: | --- |
| 5 stars | 4 stars | One for Ava |
| 5 stars | 0 stars | One for Ava |
| 1 star | 4 stars | One for Ben |
| 4 stars | 4 stars | Equal support |
| Blank | 0 stars | Equal support under blank-as-zero rules |

The first two voters both prefer Ava to Ben. The first gives Ava a one-star advantage and the second gives her a five-star advantage. Each still contributes one vote for Ava in the runoff. See [how the same nine rankings can produce two different STAR winners](name.md#what-does-second-place-mean).

If those are the only two candidates, Ava has 15 stars and Ben 12. **Ava wins the runoff 2–1. Two ballots show equal support.** The fourth voter gave each finalist four stars. The fifth added zero to both. Each adds zero to the runoff margin for a different reason. Report the number of equal-score ballots. A tie on the form cannot tell us how strongly the voter felt or whether the tie was intentional.

A [no-preference vote](https://masiarek.github.io/star-voting-library/01_STAR/04_Real_Elections/abstain_bugs/bv11_6xhfp8_full_equal_support.html) in this runoff and an [exhausted ranked ballot](exhaustion.md) can both leave the margin unchanged. The distinction is whether a usable comparison was recorded and what the rules did with the rest of the ballot.

## How should we count rankings?

On the [nine complete ballots](name.md), Cam would beat both rivals, yet is eliminated first. This is the strongest reason I favor **Ranked Robin** over instant runoff. It compares every pair, credits a win to the candidate preferred by more voters in each matchup and elects the candidate with the most wins. A candidate who beats every rival wins outright.

There may be a **cycle**. Ava beats Ben, Ben beats Cam and Cam beats Ava. Now all three have one win. The election needs a tie procedure. Other [Condorcet methods](https://pref-voting.readthedocs.io/en/latest/margin_based_methods.html) make different choices in that situation.

- [Ranked Pairs](pairs.md) keeps stronger victories first and skips any that would close a loop.
- **Minimax by margins** chooses the candidate whose worst defeat is smallest.
- **Schulze** compares the strongest paths of victories between rivals. A path is only as strong as its weakest victory.

All three can use local head-to-head counts. [STAR Voting and Ranked Robin also let precincts publish totals anyone can add](audits.md).

## Would STAR have changed Alaska?

The [Alaska rankings](alaska.md) cannot tell us what scores voters would have given. We can prove the ambiguity by constructing two sets of scores that preserve every ordering in the published three-person profile.

In both exercises, give the first name five stars and the last or omitted names zero. Give a second name four stars except when it is Begich. On the 81,456 ballots with Begich second, try one star and then two.

| Begich when second | Begich total | Palin total | Peltola total | Automatic runoff |
| --- | ---: | ---: | ---: | --- |
| 1 star | 350,506 | 421,657 | 455,471 | Peltola beats Palin 91,266–86,026 |
| 2 stars | 431,962 | 421,657 | 455,471 | Begich beats Peltola 87,859–79,451 |

One extra star per affected ballot changes who advances. **Both are hypothetical.** Even though voters' orders stay the same, their scores can lead to different elections. A claim that STAR certainly would have elected Begich goes beyond the data.

[Read Clelland’s analysis](clelland.md) for a condition that would guarantee Begich a place in the runoff under this scoring model and a separate check of the Approval calculation.

## Would opposite ballots cancel?

The Equal Vote Coalition proposes a [test of balance](https://www.equal.vote/equalvote). One instructive check is to add a ranking and its exact reverse. Every head-to-head margin stays unchanged. In STAR, pairing each score with five minus that score adds five stars per candidate and cancels the pairwise margins. This describes the main count before any special tiebreaker.

Try adding 5,164 ballots each for **Begich → Palin → Peltola** and **Peltola → Palin → Begich** to the Alaska reconstruction. All pairwise margins stay fixed. First choices become Begich 58,974, Palin 58,973 and Peltola 80,963. Palin goes out by one vote. Begich wins 93,023–84,615. Previously Peltola won.

This exercise tests cancellation by exact reverses. It is a claim about arithmetic. The legal meaning of equal voting rights is a [separate question](claims.md).
