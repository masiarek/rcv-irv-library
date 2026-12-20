# Is a skipped rank a blank or an exhausted ballot?

A voter leaves ranks one and two empty and marks Ava third. In Alaska's sample report that ballot belongs in the “Blanks” row. It never supported a candidate in round one.

In [RCV-IRV](https://masiarek.github.io/star-voting-library/06_Other/RCV_IRV/concepts/RCV-IRV-confusing-name.html), a report can describe either **what the voter marked** or **what the count did with the ballot**. Check the column labels before comparing two elections.

## Alaska’s sample, one mark at a time

An empty rank and an eliminated candidate are different. [Change one ballot and follow its path](exhaustion.md#change-one-ballot) to see a transfer past an eliminated choice. The examples below deal with marks on the ballot itself.

These examples use the [2022 Alaska guide, pages 16–17](https://www.elections.alaska.gov/doc/mp/2022/2022Primary%26SpecialGeneral.pdf#page=16). A dash means a blank rank.

| Marks in order | What happens |
| --- | --- |
| — → Ava → Ben | One gap. Count Ava if she is still in. |
| — → — → Ava | Two leading gaps. Report a blank, even with a third mark. |
| Cam → — → — → Ava | Count Cam first. When Cam goes out the double gap blocks Ava. |
| Cam → Ava and Ben tied | Count Cam first. If the count reaches that overvote it stops. |
| Cam → Dee → Ava | If Cam and Dee go out, count Ava while she remains. |

Alaska's [training report, page 2](https://www.elections.alaska.gov/doc/RcvDetailedRptSample.pdf#page=2) shows 13 + 7 + 5 + 9 = **34 continuing**. There are also **2 blanks, 1 overvote and 0 in the exhausted row**. All 37 ballots are accounted for. The two blanks could be empty contests or two leading skips. The report does not break that number down.

## When “exhausted choices” is a narrower category

In [Benton County’s 2022 report for Corvallis mayor, page 1](https://re.bentoncountyor.gov/wp-content/uploads/2023/12/2022Nov08-RCV.pdf#page=1), “Ballot Exhausted” heads three separate rows. Here is the arithmetic.

| Report row | Round 1 | Change | Round 2 |
| --- | ---: | ---: | ---: |
| By overvotes | 22 | +14 | 36 |
| By undervotes | 3,181 | +838 | 4,019 |
| By exhausted choices | 0 | +78 | 78 |
| Continuing | 20,676 | −930 | 19,746 |
| All ballots | 23,879 | 0 | 23,879 |

Only **78 of the 930** newly inactive ballots sit in the “exhausted choices” row. Quoting 78 as all ballots that ceased counting would miss 852. Quoting all 4,133 inactive ballots as votes lost *during transfers* would include the 3,203 already inactive at the start. Charles Maughan beat Andrew Struthers 9,890–9,856. The margin of 34 cannot tell us what any unrecorded preference would have been.

### Reading the 2020 worksheet

A November 25, 2020 Benton County example with 52,954 ballots uses the same three labels. The continuing count falls from 49,583 to 49,337, a drop of **246**. The three increases are 11 overvotes, 198 undervotes and 37 exhausted choices. Only 37 fall in the last category.

Those figures come from a supplied worksheet. The county’s [published cumulative results, page 7](https://re.bentoncountyor.gov/wp-content/uploads/2023/12/2020Nov03_Cumulative-Results.pdf#page=7) show 29,058 for Xan Augerot where the worksheet shows 29,081. The source of that difference is unresolved. Use the linked 2022 report for a publicly reproducible comparison.

## What would make reports easier to check?

Give the initial number of usable ballots, each later transfer and a reason for each newly inactive ballot. Preserve the original report's categories. Report both the percentage of starting votes and the percentage still active. A row total by itself cannot distinguish [backups that disappeared early](exhaustion.md#red) from a voter who ran out of spaces after successful transfers.
