# Is instant runoff worse than choose-one voting?

It depends on the test. The video [*Why IRV Is Worse Than FPTP*](https://www.youtube.com/watch?v=PBydHxxu-IA) raises real problems with exhaustion and counting. Its stronger conclusions about security, political parties and constitutionality need different evidence.

**FPTP** means first past the post, also called choose-one plurality. Whoever gets the most votes wins. **[RCV-IRV](https://masiarek.github.io/star-voting-library/06_Other/RCV_IRV/concepts/RCV-IRV-confusing-name.html)** uses rankings and successive elimination to select a single winner. A fair comparison needs a reason for preferring one result.

## Give each method the same test

Suppose four voters rank Ava > Ben > Cam, three rank Ben > Ava > Cam and two rank Cam > Ben > Ava. Choose-one elects Ava on first preferences. Instant runoff drops Cam and elects Ben 5–4. Ben also beats Cam 7–2. A reader who wants the head-to-head winner has a reason to prefer the runoff here.

Change where voters put their second choices. The [nine-ballot example](name.md) keeps the same first-choice totals and elects the same two winners under these rules. Now Cam beats both rivals. Neither method elects Cam. That is a stronger case for comparing all pairs than for returning to choose-one voting.

## Check the video by timestamp

| Point in the video | Assessment |
| --- | --- |
| [04:00 · Success rate](https://www.youtube.com/watch?v=PBydHxxu-IA&t=240s) | The 42.11% figure on the slide concerns which implementations qualify under the speaker's definition. I could not reproduce the original list and denominator. It cannot be read as the fraction of elections that got the winner right. |
| [06:30 · Voter satisfaction](https://www.youtube.com/watch?v=PBydHxxu-IA&t=390s) | Simulation results depend on how preferences, voter strategy and satisfaction are modeled. A model score cannot establish the share of real voters who are satisfied. |
| [10:00 · Uncounted votes](https://www.youtube.com/watch?v=PBydHxxu-IA&t=600s) | A ballot can lose its say in the final. Check [where its last vote went](exhaustion.md). A vote for a losing finalist remains in that final total. |
| [16:00 · Precinct counting](https://www.youtube.com/watch?v=PBydHxxu-IA&t=960s) | First-choice totals miss the transfers. [Coordinated local rounds](audits.md) are possible. Timing also depends on when ballots arrive and how officials verify them. |
| [17:30 · Security](https://www.youtube.com/watch?v=PBydHxxu-IA&t=1050s) | Counting location alone cannot establish the security of an election. Ask what independent evidence exists, how officials protected the records and what [audit](audits.md) was actually performed. |
| [23:00 · Two parties](https://www.youtube.com/watch?v=PBydHxxu-IA&t=1380s) | [Center squeeze](alaska.md) can happen. One example cannot predict how parties will organize over years of elections. |
| [27:00 · Constitutionality](https://www.youtube.com/watch?v=PBydHxxu-IA&t=1620s) | A transfer replaces a previous allocation. Each continuing voter has one vote in a round. In [*Dudum v. Arntz*](https://cdn.ca9.uscourts.gov/datastore/opinions/2011/05/20/10-17198.pdf) the Ninth Circuit rejected a challenge to San Francisco's particular restricted system. The blanket claim goes beyond that record. |

## What I would keep

Compare the extra information needed for each count. Ask what the final percentage measures and whether the head-to-head winner survived. Those are questions a reader can check on the published numbers. The claim that one system always performs worse needs a test, a comparison set and measurements.

For a second debate, read [FairVote's assessment of STAR](https://fairvote.org/report/explaining_fairvote_s_position_on_star_voting/) alongside [STAR advocates' response to FairVote](https://www.starvoting.org/diane_silver_fairvote). A strategy that works on an invented set of ballots demonstrates a possibility. Its frequency in real elections is a separate research question. See [the direct check of FairVote’s claims](fairvote.md).
