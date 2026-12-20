# How can 9 of 20 win? The Post-it election

**Purple wins with nine votes.** All 20 ballots counted at the start. Where did the other eleven go? Eight still support Green. Three have run out of choices. That distinction explains both the result and a surprise about Blue.

[Watch *How does RCV work? – With Post-its!* on YouTube ↗](https://youtu.be/Vte4nly_Neg) · Equal Vote Coalition · 5 minutes

[A proposed follow-up video](post-it-follow-up.md) adds a fifth color. Can a voter fill all three spaces and still miss both finalists?

The team is picking a color. Each voter stacks up to three Post-its, favorite on top. The video calls the method RCV. The rule it demonstrates is **[RCV-IRV](https://masiarek.github.io/star-voting-library/06_Other/RCV_IRV/concepts/RCV-IRV-confusing-name.html)**, or instant runoff. Only the top color still in the race counts on each stack. [Other rules can use the same rankings differently](name.md).

## Count the stacks

<!-- postit-demo -->

1. **[First choices · 1:11](https://youtu.be/Vte4nly_Neg?t=71)**. Purple has 7, Blue 5, Green 5 and Pink 3. Eleven votes would be a majority of 20. No one has eleven. Pink is last.
2. **[Take off Pink · 1:23](https://youtu.be/Vte4nly_Neg?t=83)**. One stack reveals Green, another reveals Purple and one has nothing underneath. That last ballot is **[exhausted](exhaustion.md)**. Purple now has 8, Green 6 and Blue 5. Ten would win among the 19 active ballots.
3. **[Take off Blue · 1:37](https://youtu.be/Vte4nly_Neg?t=97)**. Two votes move to Green and one moves to Purple. The other two voters listed Blue then Pink. Pink is already out. Those two ballots also exhaust.
4. **[Count the final · 1:52](https://youtu.be/Vte4nly_Neg?t=112)**. Purple beats Green **9–8**. Each of the 20 ballots is accounted for. Nine is **52.9% of 17 active ballots** and **45% of the original 20**. A report that gives only the first percentage hides the change in the total. [Explore both majorities](majority.md).

## Why didn’t my second choice count?

At [2:15](https://youtu.be/Vte4nly_Neg?t=135), a Green voter asks about Blue. Compare two stacks.

| Your stack, favorite first | What your vote did |
| --- | --- |
| Blue → Pink | Counted for Blue. When Blue left, Pink was already out. Your ballot exhausted. |
| Green → Blue → Pink | Counted for Green through the final. Green lost, but your ballot stayed active. Blue never received it. |

**Losing in the final is different from being eliminated while counting continues.** There is no later round in which Green’s supporters can transfer to Blue. The promise that a backup will count whenever a favorite loses overlooks this case.

## What happens if Blue faces Purple?

[At 3:17 the video rewinds](https://youtu.be/Vte4nly_Neg?t=197) to the 8–6–5 count. It sets Green aside instead of Blue. Five of Green’s six votes go to Blue and one goes to Purple. Now **Blue beats Purple 10–9**. Only the Pink-only ballot lacks a choice. The two Blue → Pink ballots stay in play because Blue survives.

This is a useful **what-if**. The counting rule requires eliminating Blue with five at that stage. Blue can defeat Purple directly even though Blue never reaches that contest. To call Blue the [Condorcet winner](glossary.md), we would also have to establish that Blue beats every other color. This one comparison cannot do that.

## What the demonstration proves

At [3:46](https://youtu.be/Vte4nly_Neg?t=226) the presenters argue that some voters have more power. You can see that some backups matter and others never get used. Each active stack still contributes exactly one vote per round. Whether that gives voters equal influence is a separate question, and the video gives no measure of influence.

At [4:18](https://youtu.be/Vte4nly_Neg?t=258) they recommend [STAR Voting](alternatives.md). Voters give each candidate zero to five stars. The two highest score totals advance, then each ballot supports whichever finalist it scored higher. The Post-its give an order. They cannot tell us whether a voter would give a second choice one star or four. We need actual scores or explicit assumptions to predict the finalists.

## Compare a variation on BetterVoting

[Open the three counts on BetterVoting · BV2176 ↗](https://bettervoting.com/p8dp28/results). This related example starts with **7 Purple, 4 Blue, 6 Green and 3 Pink**. The video starts with **7, 5, 5 and 3**. Both produce Purple’s 9–8 victory, but the transfers differ. The variation supplies full ballot groups and illustrative scores so you can also check [Ranked Robin and STAR](https://masiarek.github.io/star-voting-library/method_comparisons/postit_rcv_example/bv2176_p8dp28_postit_rcv_example.html).

Try counting again with [all voters ranking every candidate](vote-splitting.md). Exhaustion disappears. The order in which candidates leave can still change the winner.
