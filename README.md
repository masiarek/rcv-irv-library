# RCV-IRV Library

[**Read the library on GitHub Pages**](https://masiarek.github.io/rcv-irv-library/)

A critical guide to single-winner [RCV-IRV](https://masiarek.github.io/star-voting-library/06_Other/RCV_IRV/concepts/RCV-IRV-confusing-name.html), or instant runoff voting. We use RCV for ranked choice voting more broadly. A ranked ballot can be counted in many ways.

**Try nine ballots with three counting rules.** When every voter ranks everyone, the instant runoff can still eliminate a candidate who would beat each rival. The [opening example](https://masiarek.github.io/rcv-irv-library/) lets you compare the winners. [See the nine synthetic ballots on BetterVoting](https://bettervoting.com/jxq634/results).

## Start here

- [RCV as an umbrella term](guides/name.md) · [Vote splitting](guides/vote-splitting.md) · [Interactive center squeeze](https://masiarek.github.io/rcv-irv-library/center-squeeze.html)
- [Seven common claims](guides/misconceptions.md) · [Utah’s majority claim](guides/utah.md) · [Ballot usability](guides/ballot-usability.md)
- [Which FairVote claims hold up?](https://masiarek.github.io/rcv-irv-library/fairvote.html) Check what “next choice,” “majority” and “spoiler” mean.
- [Counting each round](guides/rules.md) · [Glossary](guides/glossary.md)
- [Four paths through the count](https://masiarek.github.io/rcv-irv-library/exhaustion.html) · [Ranking limits](https://masiarek.github.io/rcv-irv-library/truncation.html) · [Decision chart](guides/intent.md)
- [Reading reports](guides/reports.md) · [Overvotes and spoiled ballots](guides/marks.md)
- [Alaska](guides/alaska.md) · [Clelland’s paper](guides/clelland.md) · [Maine](guides/maine.md) · [Monotonicity](guides/reversals.md) · [Three small elections](guides/paradoxes.md)
- [Equal ranks, Ranked Robin and STAR Voting](guides/alternatives.md) · [Local counting and audits](guides/audits.md) · [Ranked Pairs](guides/pairs.md)
- [Majority of which votes?](guides/majority.md) · [An examination of 182 elections](guides/majoritarian-failure.md)
- [Equal Vote’s Post-it video and interactive count](guides/post-its.md) · [Instant runoff vs choose-one video](guides/claims.md)
- [Original four-color video](https://youtu.be/Vte4nly_Neg) · [Five-color follow-up video](https://masiarek.github.io/rcv-irv-library/post-it-follow-up.html#watch) · [Try adding Purple fourth](https://masiarek.github.io/rcv-irv-library/post-it-follow-up.html#change-one-ballot) · [Printable proposal and script](docs/post-it-follow-up.pdf)

## How to read the evidence

The articles distinguish official tallies, academic reconstructions, invented examples and editorial judgments. A counterexample can disprove a guarantee. It cannot establish how frequently a problem occurs. A missing mark alone cannot establish a voter's intent.

The numerical examples use invented profiles or already published aggregate counts. The code demonstrates the stated rules for those examples. It does not implement a jurisdiction's election system or conduct an audit.

## Check the arithmetic

With Python 3.9 or later, run the following from the repository root.

```sh
python3 -B counts.py
python3 -B -m unittest -v
```

The tests recalculate the small elections by crossing names off lists, explore tied eliminations, check historical arithmetic, and check the generated pages for missing local links and anchors.

## Edit and preview

Edit articles in `guides/`, templates and styling in `web/`, and the directory in `build.py`. The four ballot trails are generated from `counts.py`. GitHub Pages serves the checked-in `docs/` directory.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -B build.py
.venv/bin/python -B -m unittest -v
.venv/bin/python -m http.server 8000 --bind 127.0.0.1 --directory docs
```

Visit [the local preview](http://127.0.0.1:8000/). Include regenerated pages with any changes to their source.

After editing the Post-it video proposal, rebuild the library and run `uv run --no-project --with playwright python -B tools/print_proposal.py`. This optional print step uses Google Chrome and Poppler’s `pdfinfo`. Check that the ballot setup and shooting script each fit on one page. Links in the PDF point to the public guides.

[Suggest a correction](https://github.com/masiarek/rcv-irv-library/issues) with the page, statement and relevant source or calculation. Use invented ballots or published aggregate tables. Please keep personal information out of examples.

## Licence

Free to use, change and republish under the [MIT licence](https://github.com/masiarek/rcv-irv-library/blob/main/LICENSE). Linked videos and quoted sources belong to their owners.
