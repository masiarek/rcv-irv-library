# Can a candidate win by losing support?

Yes. Moving some voters away from a losing candidate can change who leaves first. The same candidate can then win the final. We can reproduce this with only 29 voters and three complete rankings.

[Warren D. Smith’s example](https://rangevoting.org/CompleteIdioticIRV.html) uses 57 voters and suggests two smaller versions. Here are all three, independently counted under ordinary [RCV-IRV](https://masiarek.github.io/star-voting-library/06_Other/RCV_IRV/concepts/RCV-IRV-confusing-name.html). In each exercise, start again from the original ballots.

## Count one column at a time

| Ballots | 57 voters | 40 voters | 29 voters |
| --- | ---: | ---: | ---: |
| A > B > C | 18 | 12 | 9 |
| B > C > A | 24 | 17 | 12 |
| C > A > B | 15 | 11 | 8 |
| First out | C | C | C |
| A beats B | 33–24 | 23–17 | 17–12 |

B leads on first choices. C has the fewest and every C ballot moves to A. In the 57-voter column, A beats B 33–24, B beats C 42–15 and C beats A 39–18. The other columns have the same cycle. No candidate beats every rival.

## Move two voters in the smallest election

Suppose two of B's twelve supporters now prefer C to B. They change **B > C > A** to **C > B > A**, keeping A last. Now A has 9, B has 10 and C has 10. A leaves. The nine A ballots go to B, who wins **19–10**. B lost first choices and went from loser to winner.

Now restore the original 29 ballots. Five voters raise A from last to first, keeping B ahead of C. The first totals become A 14, B 7 and C 8. B leaves, sending all seven votes to C. **A loses 14–15 after gaining five first choices.**

## Test all three sizes

A **monotonicity failure** occurs when greater support hurts a candidate, or less support helps. The table also checks three other changes. Each cell gives the number of affected ballots where relevant and the new result.

| Change to the original election | 57 voters | 40 voters | 29 voters |
| --- | --- | --- | --- |
| Lower B from first to second on B > C > A | 4 changed, B wins 38–19 | 2 changed, B wins 27–13 | 2 changed, B wins 19–10 |
| Raise A from last to first on B > C > A | 10 changed, C wins 29–28 | 7 changed, C wins 21–19 | 5 changed, C wins 15–14 |
| Those same voters stay home | 10 absent, C wins 29–18 | 7 absent, C wins 21–12 | 5 absent, C wins 15–9 |
| Remove B from all ballots | C wins 39–18 | C wins 28–12 | C wins 20–9 |
| Reverse every ranking | A wins 39–18 | A wins 28–12 | A wins 20–9 |

The voters who stay home prefer C to A. By sitting out they get a winner they like better. This is a **participation failure**, often called a *no-show paradox*. Removing the losing candidate B changes the winner, a common test for a **spoiler**. Reversing every preference and still electing A shows a failure of **reversal symmetry**.

Each example is a test of possibility. The column counts are designed to expose the behavior. They say nothing about its frequency. Compare [documented election profiles](reversals.md).

## Divide the 57 voters into precincts

| Precinct | A > B > C | B > C > A | C > A > B | Local result |
| --- | ---: | ---: | ---: | --- |
| East | 5 | 7 | 7 | B wins 12–7 |
| North | 4 | 7 | 8 | B wins 11–8 |
| South | 9 | 10 | 0 | B wins 10–9 |
| All | 18 | 24 | 15 | A wins 33–24 |

East and North eliminate A. South already has a majority for B with A on nine votes, B on ten and C on zero. There is no elimination there. Together they eliminate C. This shows why [local winners cannot replace the combined count](audits.md). It is a different test from asking [whether compact local summaries can be added](pairs.md).
