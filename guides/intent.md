# Did the count respect my ballot?

First trace what the ballot did. Then ask what the voter wanted. A result sheet can settle the first question. The voter may be the only person who can answer the second.

In [RCV-IRV](https://masiarek.github.io/star-voting-library/06_Other/RCV_IRV/concepts/RCV-IRV-confusing-name.html), or instant runoff voting, an active ballot supports the highest valid candidate still in the race. Start with the **deciding round**. These paths assume a final between two candidates. If a count stops earlier, apply the same question to every candidate still standing.

## Follow the ballot

<div class="flow" aria-label="Decision chart for one contest" role="group">
<p class="fork">Did this ballot count for a candidate in the deciding round?</p>
<div class="branch">
<section><h3>Yes · Still active</h3>
<p><b>A · For the winner</b>It may have transferred, or stayed with its first choice.</p>
<p><b>B · For the runner-up</b>It added one vote to the losing total. A ballot listing only this finalist is one example.</p>
<p class="blue"><b>C · For the runner-up, with unused backups</b>The ballot stayed active. Some lower preferences never became its vote. <a href="exhaustion.md#blue">Follow Ben’s voter</a>.</p></section>
<section><h3>No · Find the first round it missed</h3>
<p><b>D · Overvote</b>Did two names share a rank that the rules treat as a stop?</p>
<p><b>E · Blank or skipped rank</b>Did the gap prevent the count from reaching a usable name? <a href="reports.md">Check the local report</a>.</p>
<p class="yellow"><b>F · All spaces filled</b>Were all the named candidates gone while others were left off the form? A <a href="truncation.md">rank limit</a> could matter.</p>
<p class="green"><b>G · Spaces left open</b>Were all the listed names gone? The voter may have chosen to stop. <a href="exhaustion.md#green">See a one-name ballot</a>.</p></section>
</div>
<p class="red"><b>Check the order too</b>Had every backup already left when the favorite went out? That is the <a href="exhaustion.md#red">red example</a>. It can occur under F or G.</p>
</div>

## Why these questions come first

C is a special case of B. A lower preference can go unused on a winner's ballot too. Calling a ballot “stuck” would miss that it kept supporting the preferred finalist. A voter's **runner-up** means their second choice. The election's **runner-up** means the candidate who finished second. They can be different people.

For D and E, apply the local rule when the mark is reached. An overvote further down the ballot might never be reached. A skipped rank might be allowed. Record a first-round blank separately from a ballot that later stopped transferring. Repeated names need their [own rule](rules.md).

For F and G, a full set of spaces and a short list are observable. Whether someone wanted to name another candidate usually is not. [Compare FairVote’s two categories](fairvote.md#how-often-do-voters-run-out-of-ranks). Ask what extra preference the voter wanted to express, whether the form allowed it and whether the count ever compared those two candidates.

## A useful test for a claim about intent

A ballot says Ben first, Cam second and Ava third. Ben loses to Ava. The count used the voter's preference for Ben over Ava. It never allocated a vote to Cam over Ava. Both descriptions are true. To claim that using that other preference would have changed the winner, show the other ballots and the alternative rule. [Alaska provides that test](alaska.md).
