"""Build the static library in docs/ from Markdown, counts and small local assets."""

from hashlib import sha256
from html import escape
from pathlib import Path
import re
import shutil
from markdown import Markdown
from counts import CASES, NAMES, count, top

BASE = Path(__file__).resolve().parent
DEST = BASE / "docs"
REPO = "https://github.com/masiarek/rcv-irv-library"
SITE = "https://masiarek.github.io/rcv-irv-library/"
ASSET_VERSION = sha256(
    (BASE / "web/library.css").read_bytes() + (BASE / "web/library.js").read_bytes()
).hexdigest()[:12]
TERMS = "https://masiarek.github.io/star-voting-library/06_Other/RCV_IRV/concepts/RCV-IRV-confusing-name.html"
GROUPS = [
    (
        "Start here",
        [
            (
                "name",
                "See the family of ranked methods and how different rules count the same nine ballots.",
            ),
            (
                "vote-splitting",
                "Eleven voters rank everyone. A compromise candidate loses and a losing candidate changes the winner.",
            ),
            (
                "fairvote",
                "Check the promises about backups, majorities and spoilers against actual counts.",
            ),
            (
                "misconceptions",
                "Check seven common claims and the promise that everyone gets to vote again.",
            ),
            (
                "utah",
                "Check Utah RCV’s majority and spoiler claims against a local election and a fully ranked example.",
            ),
            (
                "rules",
                "Follow the piles of ballots through transfers, skipped ranks and eliminations.",
            ),
            ("glossary", "Look up a voting term or the label on a results sheet."),
        ],
    ),
    (
        "Ballot limits and exhaustion",
        [
            (
                "ballot-usability",
                "Compare equal ranks, skipped columns and the effort of marking instant runoff, Ranked Robin and STAR ballots.",
            ),
            (
                "post-its",
                "Watch Equal Vote’s Post-it video, follow 20 ballots and try the alternate final between Blue and Purple.",
            ),
            (
                "post-it-follow-up",
                "Watch a follow-up to the Post-it video. Fill all three spaces, add a fifth color and try adding Purple fourth.",
            ),
            (
                "majority",
                "How can 55% be 46.2%? Test an artificial majority, the majority criterion and Oregon’s ballot title.",
            ),
            (
                "majoritarian-failure",
                "Read Graham-Squire and McCune’s study of 182 elections. Why did 95 winners finish at or below half?",
            ),
            (
                "exhaustion",
                "Follow four voters through four rounds. See when a preference goes unused and when a ballot stops.",
            ),
            (
                "truncation",
                "Ten voters reveal a tie. With five candidates, two missing fourth choices turn a win into a loss.",
            ),
            (
                "intent",
                "Use a decision chart to tell what happened to one ballot and what remains unknown.",
            ),
            (
                "reports",
                "Read Alaska’s sample and the categories in a Benton County report.",
            ),
            (
                "marks",
                "Check the claim of seven times as many errors against the San Francisco figures.",
            ),
        ],
    ),
    (
        "Elections and counterexamples",
        [
            (
                "center-squeeze",
                "Move one transfer among 100 voters and see who wins after the compromise candidate leaves.",
            ),
            (
                "alaska",
                "Reconstruct the 2022 special election, then compare Begich separately with Palin and Peltola.",
            ),
            (
                "clelland",
                "Explore 81,456 second choices in Clelland’s Alaska study. Check the assumptions behind her predictions.",
            ),
            (
                "maine",
                "Trace 8,253 inactive ballots through the 2018 House count. Which majority did the winner earn?",
            ),
            (
                "reversals",
                "Move X up on two ballots. See who wins, then check Alaska, San Francisco and Burlington.",
            ),
            (
                "paradoxes",
                "Try three sizes of the same election. Move two voters, stay home or reverse every ranking.",
            ),
        ],
    ),
    (
        "Alternatives and verification",
        [
            (
                "alternatives",
                "Compare equal ranks, STAR scores, the automatic runoff and Ranked Robin.",
            ),
            (
                "audits",
                "Add two precinct sheets. Separate tabulation, reporting delays and paper audits.",
            ),
            (
                "pairs",
                "Add 200 voters’ head-to-head results. Resolve a cycle and check the matrix size.",
            ),
            (
                "claims",
                "A timestamped check of a video arguing for first past the post over instant runoff.",
            ),
        ],
    ),
]
INDEX = {slug: (group, desc) for group, items in GROUPS for slug, desc in items}
GUIDES = {}
for slug in INDEX:
    source = (BASE / "guides" / (slug + ".md")).read_text()
    title, body = source.split("\n", 1)
    assert title.startswith("# ")
    GUIDES[slug] = (title[2:].strip(), body.strip())
assert set(INDEX) == {p.stem for p in (BASE / "guides").glob("*.md")}


def ballot_paths(*, colors=False):
    """Replay the same 18-ballot count with the labels used in each lesson."""
    focus, original = CASES["red"]
    names = dict(A="Purple", B="Green", C="Blue", D="Pink", E="Gold") if colors else NAMES
    buttons, panels = [], []
    for ranking, label, note in (
        ("CDE", f"{names['E']} third", f"{names['D']} and {names['E']} are out. No valid choice remains."),
        ("CDA", "Ava third", "Skip Dee. Ava receives the vote at rank three."),
        ("CDEA", f"Add {names['A']} fourth", f"Skip {names['D']} and {names['E']}. The vote reaches {names['A']} at rank four."),
        ("CDEAB", "Rank all five", "Skip Dee and Eli. Ava receives the vote at rank four."),
    ):
        if colors and ranking not in ("CDE", "CDEA"):
            continue
        groups = original.copy()
        groups[ranking] = groups.pop(focus)
        rounds = count(groups)
        votes, inactive, _ = rounds[-1]
        active = sum(votes.values())
        path = " → ".join(names[c] for c in ranking)
        steps = "".join(
            f'<li>Round {i}<strong>{names.get(top(ranking, tally), "Exhausted" if colors else "Inactive")}</strong></li>'
            for i, (tally, _, _) in enumerate(rounds, 1)
        )
        buttons.append(f'<button type="button" data-pick="{ranking}">{label}</button>')
        panels.append(f"""<div class="one-ballot" data-rule="{ranking}">
<strong>{path}</strong><ol>{steps}</ol>
{note}<p><strong>{names["A"]} {votes["A"]} · {names["B"]} {votes["B"]}</strong> · {inactive} exhausted<br>
{names["A"]} has {votes["A"]} of {active} active votes ({votes["A"] / active:.1%}).</p></div>""")
    return f"""<div class="choices" role="group" aria-label="Change one ballot" data-start="{focus}" hidden>
{"".join(buttons)}</div><div aria-live="polite">{"".join(panels)}</div>"""


def trace(color):
    focus, groups = CASES[color]
    legend = " → ".join(NAMES[c] for c in focus)
    rows = []
    for i, (tallies, inactive, eliminated) in enumerate(count(groups), 1):
        support = NAMES.get(top(focus, tallies), "Inactive")
        status = (NAMES[eliminated] + " out") if eliminated else "Final"
        cells = "".join(f"<td>{tallies.get(c, '—')}</td>" for c in NAMES)
        rows.append(
            f'<tr><th scope="row">{i}</th><td><strong>{support}</strong></td>'
            f"{cells}<td>{inactive}</td><td>{status}</td></tr>"
        )
    names = "".join(f'<th scope="col">{name}</th>' for name in NAMES.values())
    ranks = "".join(
        f"<li><b>{n}</b> × {' → '.join(NAMES[c] for c in order)}</li>"
        for order, n in groups.items()
    )
    return f"""<figure class="trail {color}"><figcaption>Follow {legend}</figcaption>
<table><thead><tr><th>Round</th><th>This vote</th>{names}<th>Inactive</th><th>Decision</th>
</tr></thead><tbody>{"".join(rows)}</tbody></table>
<details><summary>Check the 18 starting ballots</summary><ul>{ranks}</ul>
<p>The second column follows one of the 18 votes. The candidate totals already include it.
A dash means the candidate has left.</p></details></figure>"""


def shell(slug, title, desc, main):
    home = slug == "index"
    label = "RCV-IRV Library"
    path = "" if home else slug + ".html"
    style = BASE / "web" / f"{slug}.css"
    page_style = f"<style>{style.read_text()}</style>" if style.is_file() else ""

    def link(key, text):
        page = ' aria-current="page"' if key == slug else ""
        return f'<a href="{key}.html"{page}>{text}</a>'

    return f"""<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)} · {label}</title>
<meta name="description" content="{escape(desc)}">
<link rel="canonical" href="{SITE}{path}"><meta name="theme-color" content="#124e47">
<link rel="icon" href="mark.svg"><link rel="stylesheet" href="library.css?v={ASSET_VERSION}">
{page_style}<script defer src="library.js?v={ASSET_VERSION}"></script></head>
<body class="{"home" if home else "reading"}">
<a class="skip" href="#main">Skip to content</a>
<header><div class="frame mast">
<a class="brand" href="index.html"><img src="mark.svg" width="34" height="34" alt="">{label}</a>
<nav aria-label="Main"><a href="index.html#guides">All guides</a>{link("fairvote", "FairVote claims")}{link("audits", "Local counts")}{link("glossary", "Glossary")}</nav>
</div></header>
<main id="main">{main}</main>
<footer><div class="frame"><div><b>RCV-IRV Library</b><p>An independent guide to single-winner instant runoff.</p></div>
<nav aria-label="More"><a href="{TERMS}">Terminology</a><a href="{REPO}">GitHub</a><a href="{REPO}/issues">Suggest a correction</a></nav></div></footer>
</body></html>
"""


def guide(slug):
    title, body = GUIDES[slug]
    group, desc = INDEX[slug]
    md = Markdown(extensions=["tables", "toc", "sane_lists"])
    html = md.convert(body)
    if "<!-- ballot-paths -->" in html:
        html = html.replace("<!-- ballot-paths -->", ballot_paths())
    if "<!-- color-paths -->" in html:
        html = html.replace("<!-- color-paths -->", ballot_paths(colors=True))
    for widget in (
        "limit",
        "eleven",
        "squeeze-demo",
        "reversal-demo",
        "majority-demo",
        "postit-demo",
    ):
        marker = f"<!-- {widget} -->"
        if marker in html:
            html = html.replace(marker, (BASE / "web" / f"{widget}.html").read_text())
    html = re.sub(r'<p>(<a id="\w+"></a>)</p>', r"\1", html)
    html = re.sub(r"<!-- trace (\w+) -->", lambda m: trace(m.group(1)), html)
    html = re.sub(r'href="([\w-]+)\.md(?=[#"])', r'href="\1.html', html)

    def scroll(m):
        return (
            '<div class="scroll" role="region" aria-label="Table" tabindex="0">'
            + re.sub(r"<th>", '<th scope="col">', m[0])
            + "</div>"
        )

    html = re.sub(r"<table>.*?</table>", scroll, html, flags=re.S)
    html = html.replace("<p>", '<p class="intro">', 1)
    toc = "".join(
        f'<a href="#{t["id"]}">{escape(t["name"])}</a>'
        for t in md.toc_tokens
        if t["level"] == 2
    )
    keys = list(INDEX)
    nextkey = keys[(keys.index(slug) + 1) % len(keys)]
    words = len(body.split())
    main = f"""<div class="frame article">
<aside><div class="rail"><a class="back" href="index.html#guides">← All guides</a>
<nav aria-label="In this guide"><p class="eyebrow">In this guide</p>{toc}</nav>
<a class="source" href="{REPO}/blob/main/guides/{slug}.md">Page source ↗</a></div></aside>
<article>
<div class="kicker"><span>{group}</span> <span>{max(2, round(words / 190))} min read</span></div>
<h1>{escape(title)}</h1>{html}
<div class="next"><span class="eyebrow">Read next</span><a href="{nextkey}.html">{escape(GUIDES[nextkey][0])} →</a></div>
</article></div>"""
    return shell(slug, title, desc, main)


def home():
    intro = (BASE / "web" / "intro.html").read_text().replace("@TERMS@", TERMS)
    sections = []
    for i, (heading, items) in enumerate(GROUPS, 1):
        links = []
        for slug, desc in items:
            title, body = GUIDES[slug]
            keywords = re.sub("<[^>]+>|https?://[^ )]+", " ", body)
            keywords = escape(" ".join(keywords.lower().split()))
            links.append(f"""<a class="entry" href="{slug}.html" data-text="{keywords}">
<h3>{escape(title)}</h3><span>{escape(desc)}</span><span class="arrow" aria-hidden="true">↗</span></a>""")
        sections.append(f"""<section class="group"><div class="group-name"><span class="serial">0{i}</span>
<h2>{heading}</h2></div><div class="entries">{"".join(links)}</div></section>""")
    return shell(
        "index",
        "Where instant runoff falls short",
        "A critical guide to instant runoff with voting examples, case studies, ballot limits, precinct counting and FairVote claim checks.",
        intro + '<div id="listing">' + "".join(sections) + "</div></div>",
    )


if __name__ == "__main__":
    DEST.mkdir(exist_ok=True)
    (DEST / ".nojekyll").write_text("")
    for file in ("library.css", "library.js", "mark.svg"):
        shutil.copyfile(BASE / "web" / file, DEST / file)
    for slug in INDEX:
        (DEST / (slug + ".html")).write_text(guide(slug))
    (DEST / "index.html").write_text(home())
    print(f"Built {len(INDEX)} guides and the home page in docs/")
