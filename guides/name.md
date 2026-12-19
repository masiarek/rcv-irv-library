# RCV is an umbrella term. Which counting rule do you mean?

**Ranked choice voting (RCV)** is our name for the family of methods that let voters put candidates in order. **[RCV-IRV](https://masiarek.github.io/star-voting-library/06_Other/RCV_IRV/concepts/RCV-IRV-confusing-name.html)** is one member of that family. It uses instant runoff voting to choose a single winner.

In U.S. election guides, “RCV” often means instant runoff. [Graham-Squire and McCune explain this difference in terminology on page 2 of their study](https://arxiv.org/pdf/2301.12075#page=2). Elsewhere the same label can include multi-seat elections or any method that uses rankings. That makes a question like “Does RCV eliminate the compromise candidate?” hard to answer until we know **how the rankings are counted**.

## Which methods fit under the RCV umbrella?

| What the count does | Examples |
| --- | --- |
| Eliminate one candidate at a time | **Instant runoff (RCV-IRV)** drops the candidate with the fewest current first choices. Coombs uses the most last choices. |
| Compare every pair | **[Ranked Robin](https://masiarek.github.io/star-voting-library/05_Ranked_Robin/01_Learn/ranked_robin.html)**, **[Ranked Pairs](pairs.md#why-a-wins-a-cycle)**, **[Schulze](https://masiarek.github.io/star-voting-library/05_Ranked_Robin/01_Learn/cycle_resolution.html#the-cycle-resolution-methods-same-ballots-different-rule)** and **[Condorcet Minimax](https://masiarek.github.io/star-voting-library/07_Concepts/voting_paradoxes/minimax.html)** elect a candidate who beats every rival head-to-head whenever one exists. |
| Give points for rank | **[Borda count](https://masiarek.github.io/star-voting-library/06_Other/other_ranked_methods/borda.html)** awards more points for higher positions. |
| Include more ranks until someone has a majority | **Bucklin** counts first choices, then first and second choices together, and continues as needed. |
| Fill several seats by transferring votes | **Single transferable vote (STV)** uses a threshold for election and transfers surplus votes and votes for eliminated candidates. |

**STAR Voting** uses scores from zero to five stars. **[Approval Voting](https://masiarek.github.io/star-voting-library/04_Approval/01_Learn/approval_voting.html)** lets you mark each candidate you approve. Both let you support several candidates without submitting an ordered list. We describe them separately from ranked voting.

You can like rankings and disagree with a particular count. I favor **equal ranks** because they let voters express a tie. I also favor comparing candidates head-to-head. The next example shows why those are two separate decisions.

## Same nine ballots, three winners

Here is a complete election you can count on paper. Every voter ranks all three candidates. No ballot exhausts.

[Check the nine ballots on BetterVoting · BV2308 ↗](https://bettervoting.com/jxq634/results). The two ranked races use the orders below. The choose-one race uses only the first name on each ballot.

| Voters | First | Second | Third |
| --- | --- | --- | --- |
| 4 | Ava | Cam | Ben |
| 3 | Ben | Cam | Ava |
| 2 | Cam | Ben | Ava |

1. **Choose-one plurality elects Ava** if everyone votes for their first choice. She leads 4–3–2.
2. **RCV-IRV elects Ben.** Cam starts last and drops out. Both Cam voters prefer Ben to Ava. Ben wins 5–4.
3. **[Ranked Robin](https://www.equal.vote/ranked_robin) elects Cam.** Compare each pair using the whole order. Cam beats Ava 5–4 and Ben 6–3. Ben beats Ava 5–4. Cam has two wins, Ben one, Ava none.

Cam is the **Condorcet winner**, the candidate who would beat every rival one on one. The elimination rule discards Cam before either of those matchups can decide the election. This is a strong reason to prefer Ranked Robin if the goal is to elect such a candidate whenever one exists. [Alaska shows why it matters](alaska.md).

## What does second place mean?

Seven of the nine voters put Cam second. Was Cam almost as good as their favorite, or barely better than their last choice? Both **RCV-IRV** and **Ranked Robin** use the order on the ballot. Neither asks voters to say how big the gap is.

Try two hypothetical **STAR Voting** counts. Give each voter’s first choice 5 stars and last choice 0. On the two ballots with Cam first, give Ben 2 stars both times. Change only the score for Cam on the seven ballots with Cam second.

| Cam when second | Ava | Ben | Cam | STAR runoff |
| --- | ---: | ---: | ---: | --- |
| 1 star | 20 | 19 | 17 | Ben beats Ava 5–4 |
| 4 stars | 20 | 19 | 38 | Cam beats Ava 5–4 |

**Every ranking stays the same.** Cam gains 21 stars and replaces Ben in the runoff. STAR uses the two highest star totals to pick the finalists, then gives one vote to the higher-scored finalist on each ballot that distinguishes them.

The difference between Ben winning under RCV-IRV and Cam winning under Ranked Robin comes from **how they count rankings**. Predicting STAR’s winner requires **additional information from voters**. See [Preference vs. Support](https://masiarek.github.io/star-voting-library/07_Concepts/scores_and_ranks/preference_vs_support.html) for another example.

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

Keep the nine rankings above. With **[Borda](https://masiarek.github.io/star-voting-library/06_Other/other_ranked_methods/borda.html)**, award two points for first, one for second and zero for third. Cam gets 11 points, Ava 8 and Ben 8. With **Bucklin**, no one has five first choices. Counting the first two ranks on each ballot gives Cam 9, Ben 5 and Ava 4. Under the version choosing the largest total at that depth, Cam wins.

The methods agree about Cam here for different reasons. They can disagree on other ballots. Compare [elimination rules including Coombs](https://pref-voting.readthedocs.io/en/stable/iterative_methods.html), [how Ranked Pairs handles a cycle](pairs.md) and [how the ballot rules affect what voters can express](ballot-usability.md).

For a deeper discussion of polarization and the limits of estimating a political center from voters’ rankings, see [Atkinson, Foley and Ganz](https://illinoislawreview.org/wp-content/uploads/2024/11/Atkinson-Foley-Ganz.pdf). Winning every head-to-head comparison alone does not tell us a candidate’s ideology.
