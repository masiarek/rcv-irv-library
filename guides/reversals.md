# Non-monotonicity · Can more support make a winner lose?

**X wins with six first choices. Two voters move X up to first place. Now X loses.** No one joined or left, and nobody changed their mind about Y versus Z. The extra support changed which rival X had to face.

**Monotonicity** is the expectation that moving a winner higher on some ballots while preserving everyone else's relative order should never cost that candidate the election. These are hypothetical changes to published counts. They show what [RCV-IRV](https://masiarek.github.io/star-voting-library/06_Other/RCV_IRV/concepts/RCV-IRV-confusing-name.html) can do. They supply no evidence that voters tried to engineer the outcome.

## Try it with 17 voters

Read each row from favorite to last. Six voters start with Y. Two of them hear a convincing speech by X. Those two move X from last to first, keeping Y ahead of Z.

| Voters | Before | After |
| ---: | --- | --- |
| **2** | Y → Z → **X** | **X** → Y → Z |
| 4 | Y → Z → X | unchanged |
| 6 | X → Y → Z | unchanged |
| 5 | Z → X → Y | unchanged |

<!-- reversal-demo -->

**Before the speech.** X and Y each have six first choices. Z has five and drops out. All five Z voters put X next. X wins **11–6** over Y.

**After the speech.** X has eight first choices, one short of a majority. Y falls to four. Z still has five. Now Y leaves. All four remaining Y voters put Z next, so Z wins **9–8** over X.

This is an **upward monotonicity failure**. Read it backwards and you have a **downward failure**. A losing X becomes a winner when two people rank X lower. One changed ballot alone would leave Y and Z tied at five, so the two-ballot example avoids relying on any tie rule.

The key is that X used to win with help from Z’s voters. When Z survives, those voters stick with Z. [Endriss’s Example 2, page 10](https://staff.science.uva.nl/u.endriss/pubs/files/EndrissLPT2011.pdf#page=10), has the same count with Y and Z relabeled. It describes a two-round runoff. With three candidates and unchanged preferences, that produces the same result here.

Even [a one-place move](https://plato.stanford.edu/archives/fall2019/entries/voting-methods/#FailMono) works. Start the two changing voters at Y → X → Z instead. The first choices and the decisive transfers in both elections stay the same.

## Is this also a Condorcet failure?

**No.** A Condorcet winner would defeat every rival one on one. Look at the pairs, counting every voter who ranks one name above the other.

| Direct contest | Before | After |
| --- | ---: | ---: |
| X beats Y | 11–6 | 13–4 |
| Y beats Z | 12–5 | 12–5 |
| Z beats X | 11–6 | 9–8 |

The preferences form a [cycle](pairs.md) both times. No candidate beats both rivals, so there is no Condorcet winner to miss. X actually improves against **both** opponents and loses the election.

## Upward reversal in Alaska

In the [August 2022 special election](alaska.md), Peltola won. In a [researchers’ experiment, page 3](https://arxiv.org/pdf/2209.04764#page=3), change 6,000 Palin-only rankings to Peltola first, Palin second. Everyone else stays in place.

| First choices | Reported | After raising Peltola |
| --- | ---: | ---: |
| Peltola | 75,799 | 81,799 |
| Palin | 58,973 | 52,973 |
| Begich | 53,810 | 53,810 |

Now Palin goes out. Peltola gains 3,652 transfers and reaches 85,451. Begich takes 34,049 and reaches 87,859. **Peltola loses after gaining support.** The new opponent is the key. [Graham-Squire and McCune, pages 3–4](https://arxiv.org/pdf/2301.12075#page=3), also describe the 6,000-ballot change. In their version of Alaska’s rankings neither losing candidate could win by being moved down. For that direction, look at San Francisco.

## Downward reversal in San Francisco

[Graham-Squire and McCune, Table 2](https://arxiv.org/pdf/2301.12075#page=4) examine District 7 in 2020 after four candidates have left. In their three-candidate profile, Engardio has 14,119, Melgar 11,652 and Nguyen 10,855. Nguyen leaves. Melgar beats Engardio 18,561–16,370.

Move Engardio **down** one place on 800 ballots that rank Engardio, Nguyen, Melgar. The new totals are Engardio 13,319, Nguyen 11,655 and Melgar 11,652. Just three votes separate the bottom two. Now Melgar leaves. Of those ballots, 4,050 transfer to Engardio, 5,708 to Nguyen and 1,894 stop. **Engardio wins 17,369–17,363** despite losing support.

These calculations use the paper’s reduced profile. The [city’s official results](https://www.sfelections.org/results/20201103/data/20201201/d7/20201201_d7_detail.pdf) describe the actual election. [Read the totals round by round](https://cjerdonek.github.io/rcv-results-reporter/rcv-snippets/2020-11-03/round-pages/20201201_d7_short-rounds-en.html).

## Burlington and the compromise candidate

In the [2009 mayoral reconstruction, Table 4](https://arxiv.org/pdf/2301.12075#page=9), the last three are Wright with 3,297, Kiss with 2,982 and Montroll with 2,554. Montroll drops out. In this reduced dataset Kiss beats Wright 4,314–4,064.

Compare the same preferences directly. Montroll beats Kiss 4,067–3,477 and Wright 4,597–3,668. The method eliminated the candidate who could win either contest. This demonstrates **center squeeze** without any hypothetical voter changing a mark. It is a different test from monotonicity.

Now change the ballots. Move Kiss to first on 450 Wright-only ballots and 300 Wright → Kiss → Montroll ballots. Kiss rises to 3,732 votes. Wright falls to 2,547, seven behind Montroll. When Wright leaves, 195 of his votes reach Kiss, 1,513 reach Montroll and 839 stop. **Montroll defeats Kiss 4,067–3,927.** Here both problems appear in the same election.

## Does adding a backup hurt my favorite?

Under ordinary instant runoff, simply adding valid lower choices beneath an unchanged first choice cannot hurt that favorite. The ballot stays with the favorite until that person is eliminated or the count ends. This property is called **later-no-harm**. Reordering names can change who gets eliminated. That is why later-no-harm can hold even while monotonicity fails.

| Test | Change one ballot | What must stay fixed? |
| --- | --- | --- |
| Monotonicity | Y → X → Z becomes X → Y → Z | Y still outranks Z. |
| Later-no-harm | X alone becomes X → Y → Z | X stays on top. Only new choices appear below X. |
| Participation | A new voter submits X → Y → Z | All previous ballots stay unchanged. [See the no-show paradox](paradoxes.md). |

**What about STAR Voting?** If a winning finalist gets more stars and every other score stays fixed, that finalist stays in the top two. The strongest other finalist stays the same, and no ballot moves away from the winner in that runoff. This proves monotonicity for the ordinary single-winner rule with a fixed tie order. The same reasoning about total support is even simpler for Approval and Score voting.

[STAR can fail later-no-harm](https://www.starvoting.org/later_no_harm). Giving more stars to a backup can put that backup into the runoff against your favorite. That changes a different candidate’s score. These two tests protect different actions.

## How common is it?

[Ornstein and Norman](https://sites.lsa.umich.edu/ornstein/wp-content/uploads/sites/157/2014/09/Ornstein-Norman-2014.pdf#page=6) placed simulated voters and candidates on a map. In their competitive three-way contests, even the last-place candidate had more than roughly a quarter of the first choices. The model produced upward failures in **15% to 51%** of competitive contests across the scenarios tested, excluding ties. The 15% figure is a model result. [Miller’s analysis](https://userpages.umbc.edu/~nmiller/MONFAILURE.R2.NRM.pdf) also explains why closeness matters.

[Table 7 of the U.S. study](https://arxiv.org/pdf/2301.12075#page=12) reports upward and downward vulnerabilities in 1.6% and 1.1% respectively of its 182 contests. These are properties of the observed profiles under hypothetical changes. The [182-election sample](majoritarian-failure.md) excluded first-round majority wins but included different field sizes and margins. The authors could miss some reversals in more complicated races. Neither study measures how many people deliberately changed their votes or how often a winner was “wrong.”

## Two more elections to check

- **21 voters.** Eight rank A → B → C, seven C → B → A and six B → A → C. B leaves and A wins 14–7. Now two C voters move A to the top, keeping C ahead of B. First choices become A 10, B 6 and C 5. C leaves and B wins 11–10.
- **200 voters.** Start with the [video’s table](https://www.youtube.com/watch?v=OI232JSDwDg&t=1s). There are 74 A → B → C, 48 B → C → A, 24 B → A → C and 54 C → A → B. C leaves. A wins 128–72. For our variation, move A to first on 20 of the 24 B → A → C ballots. A now leads 94–54–52 over C and B. B leaves. Four move to A and 48 to C, so C wins 102–98.
