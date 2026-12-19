# Can more support make a winner lose?

Yes. Raising a candidate can change who gets eliminated first. The winner may then face a rival who can beat them. Lowering a loser can reverse the effect.

**Monotonicity** is the expectation that moving a winner higher on some ballots while preserving everyone else's relative order should never cost that candidate the election. These are hypothetical changes to published counts. They show what [RCV-IRV](https://masiarek.github.io/star-voting-library/06_Other/RCV_IRV/concepts/RCV-IRV-confusing-name.html) can do. They supply no evidence that voters tried to engineer the outcome.

## Upward reversal in Alaska

In the [August 2022 special election](alaska.md), Peltola won. In a [researchers’ experiment, page 3](https://arxiv.org/pdf/2209.04764#page=3), change 6,000 Palin-only rankings to Peltola first, Palin second. Everyone else stays in place.

| First choices | Reported | After raising Peltola |
| --- | ---: | ---: |
| Peltola | 75,799 | 81,799 |
| Palin | 58,973 | 52,973 |
| Begich | 53,810 | 53,810 |

Now Palin goes out. Peltola gains 3,652 transfers and reaches 85,451. Begich takes 34,049 and reaches 87,859. **Peltola loses after gaining support.** The new opponent is the key.

## Downward reversal in San Francisco

[Graham-Squire and McCune, Table 2](https://arxiv.org/pdf/2301.12075#page=4) examine District 7 in 2020 after four candidates have left. In their three-candidate profile, Engardio has 14,119, Melgar 11,652 and Nguyen 10,855. Nguyen leaves. Melgar beats Engardio 18,561–16,370.

Move Engardio **down** one place on 800 ballots that rank Engardio, Nguyen, Melgar. The new totals are Engardio 13,319, Nguyen 11,655 and Melgar 11,652. Just three votes separate the bottom two. Now Melgar leaves. Of those ballots, 4,050 transfer to Engardio, 5,708 to Nguyen and 1,894 stop. **Engardio wins 17,369–17,363** despite losing support.

This is a recount of the paper's reduced profile. The [city’s official results](https://www.sfelections.org/results/20201103/data/20201201/d7/20201201_d7_detail.pdf) describe the actual election.

## Burlington and the compromise candidate

In the [2009 mayoral reconstruction, Table 4](https://arxiv.org/pdf/2301.12075#page=9), the last three are Wright with 3,297, Kiss with 2,982 and Montroll with 2,554. Montroll drops out. In this reduced dataset Kiss beats Wright 4,314–4,064.

Compare the same preferences directly. Montroll beats Kiss 4,067–3,477 and Wright 4,597–3,668. The method eliminated the candidate who could win either contest. This demonstrates **center squeeze** without any hypothetical voter changing a mark. It is a different test from monotonicity.

## Does adding a backup hurt my favorite?

Under ordinary instant runoff, simply adding valid lower choices beneath an unchanged first choice cannot hurt that favorite. The ballot stays with the favorite until that person is eliminated or the count ends. This property is called **later-no-harm**. Reordering names can change who gets eliminated. That is why later-no-harm can hold even while monotonicity fails.

[Table 7 of the U.S. study](https://arxiv.org/pdf/2301.12075#page=12) reports upward and downward vulnerabilities in 1.6% and 1.1% respectively of its 182 contests. These are properties of the observed profiles under hypothetical changes. They do not estimate attempts at manipulation.
