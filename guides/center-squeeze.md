# How does the center get squeezed out?

Left and Right each have 35 first choices. Center has 30. Yet **65 of the 100 voters prefer Center to Left, and 65 prefer Center to Right**. Which question should decide the election?

[RCV-IRV](https://masiarek.github.io/star-voting-library/06_Other/RCV_IRV/concepts/RCV-IRV-confusing-name.html), the instant runoff method, eliminates Center for having the fewest first choices. In this example, everyone on the left and right ranks Center second. Those 70 ballots still count for their favorites when Center leaves. This is **center squeeze**.

## Move the Center voters’ second choices

All voters rank all three names. The Left voters rank Center ahead of Right. The Right voters rank Center ahead of Left. In the first example the 30 Center voters divide evenly between Left and Right as their next choice.

<!-- squeeze-demo -->

**The starting picture gives a 50–50 tie.** Left gets 35 + 15 and Right gets 35 + 15. A tie rule would decide the final. Center has already lost. Move just one of those 15 transfers from Right to Left and Left wins 51–49. Center still beats either side 65–35 in a direct comparison.

## A winner without a tie

In this [second 100-voter example](https://rangevoting.org/IrvCenterSqueeze.html), the first choices are closer. Center loses by one vote in the first elimination.

| Voters | First | Second | Third |
| ---: | --- | --- | --- |
| 35 | Right | Center | Left |
| 33 | Left | Center | Right |
| 22 | Center | Left | Right |
| 10 | Center | Right | Left |

- **First choices** give Right 35, Left 33 and Center 32.
- **The final** gives Left 33 + 22 = 55 and Right 35 + 10 = 45.
- **Center against Right** gets all 32 Center voters plus 33 Left voters. Center wins 65–35.
- **Center against Left** gets all 32 Center voters plus 35 Right voters. Center wins 67–33.

Both Center groups count in both direct comparisons. [Ranked Robin](alternatives.md) therefore elects Center. A STAR result needs scores. For instance, if all voters give their first choice 5 stars, second choice 3 and last choice 0, Center scores 364, Left 231 and Right 205. Center then beats Left 67–33 in the automatic runoff.

## Is this the same as vote splitting?

The terms describe different questions. **Vote splitting** asks how support divides across first choices. **Center squeeze** describes a broadly acceptable candidate who cannot survive that first-choice competition. A **spoiler test** asks whether removing someone who lost changes which remaining candidate wins.

In the 55–45 example, removing Right leaves Center beating Left 67–33. So the example also passes that test for a spoiler. The [eleven-voter comparison](vote-splitting.md) shows how transfers can resolve one split while leaving another.

A political spectrum is a useful way to imagine these ballots. The arithmetic only requires knowing the voters’ order of preference. A bell curve, a candidate's political label or the three first-choice totals alone cannot establish who would win each comparison. For example, if Left has 36 first choices, Right 34 and Center 30, and all Right voters put Center above Left, Center has 64 against Left. We still need to know how Left voters compare Center and Right.

## How much can one election tell us?

A **Condorcet failure** occurs when a candidate who would win every head-to-head contest loses. The August 2022 Alaska special election provides [a real example](clelland.md). The November general election with the same three main candidates did not. The August result alone cannot tell us whether changing the rule would reduce political polarization.

For more examples, see [a comparison of center squeeze across methods](https://voting-in-the-abstract.medium.com/the-center-squeeze-a-deep-dive-under-several-voting-methods-911495ba2ed9) and [the STAR Voting Library’s four-way comparison](https://masiarek.github.io/star-voting-library/method_comparisons/center_squeeze_bv2137/bv2137_ywckmg_center_squeeze.html).
