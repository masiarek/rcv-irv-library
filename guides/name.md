# Why “ranked choice voting” gets confusing

You can like ranked ballots and object to the way instant runoff counts them. Ask two questions. What can voters mark? How do those marks select the winner?

My view is that **equal ranks make a ranked ballot more useful**. They let a voter say exactly where a preference ends. The biggest weakness in instant runoff is the elimination rule. It can remove the one candidate a majority would choose over every rival.

This library uses **RCV** for the family of ranked choice methods. **[RCV-IRV](https://masiarek.github.io/star-voting-library/06_Other/RCV_IRV/concepts/RCV-IRV-confusing-name.html)** means a single winner chosen by instant runoff voting. It is our shorthand. In a U.S. election guide, “RCV” alone often means this particular count. Always check the local definition.

## Same nine ballots, three winners

Here is a complete election you can count on paper. Every voter ranks all three candidates. No ballot exhausts.

| Voters | First | Second | Third |
| --- | --- | --- | --- |
| 4 | Ava | Cam | Ben |
| 3 | Ben | Cam | Ava |
| 2 | Cam | Ben | Ava |

1. **Choose-one plurality elects Ava** if everyone votes for their first choice. She leads 4–3–2.
2. **RCV-IRV elects Ben.** Cam starts last and drops out. Both Cam voters prefer Ben to Ava. Ben wins 5–4.
3. **[Ranked Robin](https://www.equal.vote/ranked_robin) elects Cam.** Compare each pair using the whole order. Cam beats Ava 5–4 and Ben 6–3. Ben beats Ava 5–4. Cam has two wins, Ben one, Ava none.

Cam is the **Condorcet winner**, the candidate who would beat every rival one on one. The elimination rule discards Cam before either of those matchups can decide the election. This is a strong reason to prefer Ranked Robin if the goal is to elect such a candidate whenever one exists. [Alaska shows why it matters](alaska.md).

## What if I like two candidates equally?

A **strict ranking** puts one name ahead of the other. An **equal rank** lets you say “I like Ava and Cam equally, and I prefer both to Ben.” Standard U.S. instant runoff ballots generally require distinct ranks. Under [Alaska’s 2022 instructions, page 16](https://www.elections.alaska.gov/doc/mp/2022/2022Primary%26SpecialGeneral.pdf#page=16), marking two names at the same rank creates an overvote that can stop the count there.

[Ranked Robin](https://masiarek.github.io/star-voting-library/05_Ranked_Robin/01_Learn/ranked_robin.html) permits equal ranks. On a **separate** ballot marked **Ava = Cam > Ben**, here is everything the count learns.

| Matchup | What this ballot adds |
| --- | --- |
| Ava against Ben | One preference for Ava |
| Cam against Ben | One preference for Cam |
| Ava against Cam | No preference between them |

The voter can support both favorites without inventing a difference between them. There is at most one vote in any given matchup. Allowing a tie changes what a voter can say. Comparing all pairs changes what the count uses. Cam won on the original nine *strict* ballots without needing any ties.

## Names you may encounter

| Label | What to look for |
| --- | --- |
| Ranked choice voting in the U.S. | Often single-winner instant runoff, sometimes a broader group including multi-seat rules. See [FairVote’s FAQ](https://fairvote.org/ranked-choice-voting-faq/). |
| Alternative Vote (AV) | The [UK Parliament guide](https://www.parliament.uk/about/how/elections-and-voting/voting-systems/) describes this count for several parliamentary offices. The UK uses other methods too. |
| Preferential voting | Australia's [House of Representatives count](https://www.aec.gov.au/media/2025/05-17.htm) excludes the lowest candidate and redistributes preferences. The Senate has different rules. |
| Hare, or instant runoff with successive elimination | Remove the candidate with the fewest current first choices. The label alone leaves [ties, skips and batch elimination](rules.md) unspecified. |
| Single transferable vote (STV) | Usually a multi-seat proportional count with a quota and transfers of surplus votes. Check the number of seats. |

The name was already in use in [San Francisco’s 2004 election](https://archive.fairvote.org/rcv/brochures/SF_Research_IRV_Success.pdf#page=1). A later change in an organization's marketing would not establish where the name originated. Celeste Landry’s [What Is RCV Anyway?](https://lwvbc.clubexpress.com/content.aspx?page_id=5&club_id=629866&item_id=63120) documents how even advocates draw different boundaries.

## Other ways to count rankings

- **Borda** assigns points by position. With two, one and zero points on our nine ballots, Cam gets 11, Ava 8 and Ben 8.
- **Bucklin** adds support at successively deeper ranks until a majority threshold is reached. Specify what happens if several candidates reach it together.
- **Coombs** uses last-place opposition for elimination. [Compare the elimination rules](https://pref-voting.readthedocs.io/en/stable/iterative_methods.html).
- **Ranked Robin, Ranked Pairs, Schulze and Condorcet Minimax** all elect a candidate who beats every rival when one exists. They can differ when preferences form a cycle. See [alternatives](alternatives.md).

**Approval** asks whom you approve. **STAR Voting** asks for scores in stars. Neither requires ranking names in order. A criticism of how instant runoff eliminates candidates needs its own evidence before applying it to another rule.

For a deeper discussion of polarization and the limits of estimating a political center from voters’ rankings, see [Atkinson, Foley and Ganz](https://illinoislawreview.org/wp-content/uploads/2024/11/Atkinson-Foley-Ganz.pdf). Winning every head-to-head comparison alone does not tell us a candidate’s ideology.
