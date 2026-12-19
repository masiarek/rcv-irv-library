# A glossary for reading the count

When someone says a vote was “wasted,” ask what happened to it. Was there a usable mark? Did it count in an earlier round? Was it active in the final? The words below help separate those questions.

## Ballot and method

- **Ranked choice voting (RCV)** is the broad term this library uses for voting with ranked ballots. **[RCV-IRV](https://masiarek.github.io/star-voting-library/06_Other/RCV_IRV/concepts/RCV-IRV-confusing-name.html)** means the single-winner instant runoff count. [Compare the names](name.md).
- **Rank** is a place in an order. A **score** is a rating, such as four stars out of five. Equal ranks or scores let a voter express a tie where allowed.
- **Rank limit**, or **ballot length**, means the number of available ranks. A voter can use every space and still leave candidates off.
- A **partial** or **truncated ballot** ranks fewer than all candidates. A voter may stop by choice or hit a limit. **Bullet voting** lists just one name. [Try a three-rank cap](truncation.md).
- **Overvote** usually means too many choices for one position. An **undervote** means fewer marks than allowed or expected in a specified contest or rank. A **skipped rank** is a gap. A **repeat** lists a candidate more than once. [Rules vary](rules.md).
- **Spoiled ballot** can mean a paper replaced before casting. **Rejected vote** means the mark could not count under the applicable rule. **Residual votes** usually describe the difference between ballots cast and valid votes for an office. State the round and exclusions before comparing totals. [Check the terminology](marks.md).

## Following one ballot

- A **continuing candidate** is still eligible to receive votes. An **active ballot** supports one continuing candidate in the current round.
- A **transfer** moves a vote from an eliminated candidate to the highest valid remaining choice. A candidate who has already left cannot receive it.
- **Exhausted ballot** or **inactive ballot** often refers to a ballot that no longer has a usable choice. Reports can separate initial blanks and overvotes. **Exhausted choices** is one specific row in some reports. [See Benton County](reports.md).
- **Ranking-limit exhaustion** describes running out of named choices after using the permitted ranks in a larger field. Whether a voter actually wanted another rank may be unknown.
- **Unused lower ranking** means the candidate never received this ballot's vote. A vote that stayed with the losing finalist is still active. [Compare blue and yellow](exhaustion.md).
- **Equal support** in a STAR runoff means the finalist scores were equal. Neither finalist gains a margin from that ballot. Both scores still enter their respective totals. [Compare five score pairs](alternatives.md).

## Deciding the winner

- **Majority** means more than half of the stated total. **Plurality** means the largest vote total. The **majority criterion** protects a candidate who already has more than half the first choices. [Try three denominators](maine.md). A [majoritarian failure](majoritarian-failure.md) in the study’s sense means the winner’s final votes are at most half the original count. [Try the percentage calculator](majority.md).
- A **pairwise comparison** asks which of two candidates voters prefer. A **Condorcet winner** beats every other candidate in such comparisons. **Center squeeze** can eliminate a compromise candidate with few first choices despite that support. [See Alaska](alaska.md).
- A **cycle** occurs when A beats B, B beats C and C beats A. A winner then depends on the method’s rules. [Work through a cycle](pairs.md).
- A **spoiler** in one common test is a losing candidate whose removal changes the winner while the other rankings stay fixed. [Definitions differ](fairvote.md).
- **Monotonicity** means raising the winner without changing the other candidates’ order cannot make that winner lose. **Later-no-harm** protects higher choices when lower ones are added. [See the difference](reversals.md).
- **Precinct summability** asks whether compact local totals can be added to decide the winner. **Consistency** asks whether a common winner in separate groups must win the combined election. [Check both](pairs.md).
- A **cast vote record** is a digital interpretation of a ballot. An **audit** can compare reported results to independent evidence such as preserved paper ballots. Re-adding published totals checks only the arithmetic. [See the audit example](audits.md).

For official usage, compare the [U.S. Election Assistance Commission glossary](https://www.eac.gov/sites/default/files/glossary_files/Glossary_of_Election_Terms_EAC.pdf) with the instructions and report for the specific contest.
