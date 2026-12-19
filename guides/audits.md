# Which votes can a precinct count locally?

**Single-winner STAR Voting and Ranked Robin can both be counted locally.** Each precinct can publish a short table. Anyone can check the addition and reproduce the result. [Ranked Pairs](pairs.md) has the same advantage.

Ben wins both precincts. Count the same ballots together and Ben comes last. This is the practical difficulty behind the debate over central tabulation.

A **precinct** is a local voting district. **Precinct summability** asks whether each precinct can count once, publish a compact set of numbers and have anyone add corresponding numbers to recover the overall result. For [RCV-IRV](https://masiarek.github.io/star-voting-library/06_Other/RCV_IRV/concepts/RCV-IRV-confusing-name.html), or instant runoff, the next transfer depends on **who was eliminated across the whole contest**.

## Try two precincts

The 26 voters here are invented. Each arrow points to the next preference. Treat the precincts as parts of one contest. The local runoffs below illustrate a tempting mistake.

| Ranking | North | South | Together |
| --- | ---: | ---: | ---: |
| Ava → Ben → Cam | 6 | 3 | 9 |
| Ben → Ava → Cam | 4 | 1 | 5 |
| Ben → Cam → Ava | 0 | 3 | 3 |
| Cam → Ben → Ava | 3 | 6 | 9 |

<div class="flow">
<div class="branch">
<section><h3>North · 13 voters</h3><p>Ava 6 · Ben 4 · Cam 3</p><p>Cam leaves. Three votes move to Ben.</p><p class="blue"><b>Ben wins locally, 7–6</b></p></section>
<section><h3>South · 13 voters</h3><p>Ava 3 · Ben 4 · Cam 6</p><p>Ava leaves. Three votes move to Ben.</p><p class="blue"><b>Ben wins locally, 7–6</b></p></section>
</div>
<p class="fork">Add the original first choices from both precincts</p>
<p class="red"><b>Ava 9 · Ben 8 · Cam 9</b>Ben leaves first. Five of his ballots move to Ava, three to Cam. <strong>Ava wins the election 14–12.</strong></p>
</div>

The local finals feature different opponents. Adding Ben's two sevens would count transfers he never receives in the actual race. Even the **combined first totals** leave something out. Change just the five Ben → Ava → Cam ballots to Ben → Cam → Ava. Those first totals stay 9, 8 and 9, but Cam now wins 17–9.

This is a test of **consistency**. Does the same winner in both parts win the whole? It fails here. That fact alone tells us nothing conclusive about the size of the summaries we can add. [Ranked Pairs shows why](pairs.md).

This example extends [a two-district illustration](https://rangevoting.org/IrvNonAdd.html) by filling every rank. In the original, eight Ben-only ballots exhaust after he leaves. Ava and Cam tie 9–9. Here all 26 stay active and the combined winner is clear.

## What has to be centralized?

Everyone must agree on the same elimination for the next round. There are several ways to do this.

- **Gather rankings centrally.** A central tabulator can replay transfers from digital rankings called cast vote records. [Section 4 of this implementation guide](https://mgaleg.maryland.gov/cmte_testimony/2025/wam/1a7bJhJjI-_nY6NL1lEaoIiiIxoCQJdz7.pdf#page=13) describes that workflow. [Alaska](https://www.elections.alaska.gov/ballot-counting-process/counting-system-and-schedule/) reports first choices from local counting locations and conducts subsequent counts at the Director's Office.
- **Keep the ballots local.** Add first choices across locations and announce that Ben is out. North reports four transfers to Ava. South reports one to Ava and three to Cam. The totals reproduce 14–12. [Ireland's presidential count](https://www.presidentialelection.ie/wp-content/uploads/2025/08/information-note-for-candidates-at-presidential-elections.pdf#page=11) uses local counts coordinated by a national returning officer.
- **Send counts of each ranking pattern.** Our four-row table suffices here. With ten candidates there are 10! = 3,628,800 possible complete strict orders before considering partial rankings. Most will be absent in a small contest. Sending only patterns that occur can still reveal distinctive individual rankings.

So local processing can start immediately. **The cost is keeping the detailed ranking information or coordinating repeated rounds.** A physical count at one site is a design choice. The example proves that adding local winners or first totals is insufficient. For the formal question of how summary size grows with the number of candidates, see the [summability criterion](https://electowiki.org/wiki/Summability_criterion).

## Check the precinct sheets

First count who is preferred in each pair. **Ranked Robin** uses these three rows. For a second exercise with **STAR Voting**, suppose each voter gives their favorite five stars, second choice three stars and last choice zero. Because the scores preserve every comparison, STAR can reuse the same three rows. It also needs the three score totals below.

| What the precinct reports | North | South | Sum |
| --- | ---: | ---: | ---: |
| Ben vs Ava | 7–6 | 10–3 | 17–9 |
| Ben vs Cam | 10–3 | 7–6 | 17–9 |
| Ava vs Cam | 10–3 | 4–9 | 14–12 |
| Ava's stars | 42 | 18 | 60 |
| Ben's stars | 47 | 47 | 94 |
| Cam's stars | 15 | 39 | 54 |

Check Ben's 47 stars in North. Four voters give him five stars, and the other nine give him three. That makes 4 × 5 + 9 × 3 = 47.

**Ranked Robin elects Ben** because he wins both matchups. **STAR advances Ben and Ava** on scores of 94 and 60. The Ben–Ava row gives Ben the automatic runoff, 17–9. These assumed stars are one illustration. [Other scores can produce different finalists](alternatives.md).

## What can other methods send?

For ten candidates, count the numbers needed to decide an ordinary untied election. Additional reporting, tie and ballot-accounting rules may require more.

| Method | Add these local totals |
| --- | --- |
| Choose-one plurality or Approval | 10 counts, one per candidate. Approval allows multiple selections. |
| Ranked Robin or Ranked Pairs | 45 pairs. For each pair, report both directions, giving 90 counts. |
| Single-winner STAR Voting | 10 star totals and the same 90 directional counts based on higher scores. Include the ballot count to recover equal support in each pair. |

The **preference matrix** is the set of two-way comparisons. With all those comparisons, the central office never needs to request another count to identify the runoff winner. During a hand count, precincts could instead wait for the two STAR finalists and compare just that pair in a second pass. See the [STAR counting guide](https://www.starvoting.org/audit).

## Can a late ballot delay the result?

A close early elimination can change which later comparisons matter. Add two new Ben → Ava → Cam ballots to the original 26. Ben now has 10 first choices. Ava and Cam tie for last at nine, so a tie rule is needed before transfers. Both possible finals favor Ben. The old 14–12 tally cannot simply absorb two votes for Ben.

First-choice totals and provisional rounds can be published before the last ballot arrives. The elimination order may have to be recomputed. Replaying an electronic count differs from physically rescanning every ballot. Deadlines, transport and adjudication of ambiguous marks also affect timing. A particular delay needs evidence about that election.

[Maine’s 2020 explainer](https://www.maine.gov/sos/sites/maine.gov.sos/files/content/assets/RCVTabulationExplainer.2020.pdf) describes couriers bringing ballots or memory devices to Augusta. That can add time even when software runs quickly. The state also [published records for the 2018 election](https://www.maine.gov/sos/elections-voting/election-results-data/election-results-2018). Check a particular contest before drawing conclusions about public access.

**North Carolina in 2010** used a special rule in certain judicial races. [Voter instructions](https://www.nccivitas.org/files/IRV%20Info%20Sheet%202010.pdf) allowed three ranks and advanced the leading two first-choice candidates together. [FairVote reported](https://fairvote.org/press/instant_runoff_tallies_start_in_court_of_appeals_superior_court_races/) that the November 2 vote was canvassed on November 23 and runoff counting began November 29. Equipment and local procedures varied. That schedule cannot tell us how long a modern successive-elimination count would take.

## What makes checking easier?

**Addition is easy to audit informally.** Start from the local sheets above. Check that every pair accounts for the same 13 ballots in each precinct, including a column for ties if necessary. Add the stars, identify the finalists and find the correct runoff row. Someone can repeat those steps with a pencil.

**The harder question is whether the precinct sheets match the paper.** A wrong count in one precinct can add up perfectly. For STAR, a close second-versus-third score gap can matter as much as the runoff margin. For Ranked Robin, a close head-to-head result could change who has the most wins.

Recomputing a report checks arithmetic. An outcome audit uses independent evidence, usually a trustworthy paper trail. A **risk-limiting audit** has a specified minimum chance of correcting a wrong reported outcome, potentially by expanding to a full hand count.

Verifying Ava's two-vote final margin would miss the most important question here. Was Ben really last in round one? A close early elimination can require substantial work even if the final margin looks comfortable.

[RAIRE](https://arxiv.org/abs/1903.08804) develops statements about the count that can be tested against paper ballots to rule out other winners. [Boulder County describes its 2023 audit](https://assets.bouldercounty.gov/wp-content/uploads/2025/03/2024-boulder-county-clerk-and-recorder-public-accountability-and-services-report.pdf#page=2) of a ranked choice contest. Audits are possible. Judge any actual implementation by its evidence, procedures and published checks. Counting at a particular location by itself establishes neither security nor fraud.
