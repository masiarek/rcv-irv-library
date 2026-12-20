"""Check published examples, generated pages and local links. Run after build.py."""

from collections import Counter
from html.parser import HTMLParser
from itertools import combinations, permutations
from pathlib import Path
from urllib.parse import urlsplit
import unittest

import counts


def branches(profile):
    """Independent count by crossing names off lists. Explore every tied elimination."""

    def paths(rows, left, trace):
        z = Counter({c: 0 for c in left})
        for order, n in rows:
            if order:
                z[order[0]] += n
        active = sum(z.values())
        if 2 * max(z.values()) > active or len(left) <= 2:
            yield trace, dict(z), sum(profile.values()) - active
            return
        for loser, value in sorted(z.items()):
            if value == min(z.values()):
                shorter = [(s.replace(loser, ""), n) for s, n in rows]
                yield from paths(shorter, left - {loser}, trace + loser)

    return list(paths(list(profile.items()), set("".join(profile)), ""))


def results(profile):
    return {path: (z, inactive) for path, z, inactive in branches(profile)}


def matrix(profile, names="ABC"):
    return {
        a + b: tuple(
            sum(
                n
                for s, n in profile.items()
                if x in s and (y not in s or s.index(x) < s.index(y))
            )
            for x, y in ((a, b), (b, a))
        )
        for a, b in combinations(names, 2)
    }


class Counts(unittest.TestCase):
    def check(self, profile, final, out=0):
        steps = counts.count(profile)
        for z, inactive, loser in steps:
            self.assertEqual(sum(z.values()) + inactive, sum(profile.values()))
        self.assertEqual(steps[-1], (final, out, None))
        path = "".join(s[2] or "" for s in steps)
        self.assertEqual(branches(profile), [(path, final, out)])

    def test_three_methods(self):
        p = {"ACB": 4, "BCA": 3, "CBA": 2}
        self.check(p, dict(A=4, B=5))
        self.assertEqual(matrix(p), {"AB": (4, 5), "AC": (4, 5), "BC": (3, 6)})
        self.assertEqual(
            [sum(n * (2 - s.index(c)) for s, n in p.items()) for c in "ABC"], [8, 8, 11]
        )
        self.assertEqual(
            [sum(n for s, n in p.items() if c in s[:2]) for c in "ABC"], [4, 5, 9]
        )
        alt = {"ABC": 4, "BAC": 3, "CBA": 2}
        self.check(alt, dict(A=4, B=5))
        self.assertEqual(matrix(alt)["BC"], (7, 2))

    def test_second_choice_scores(self):
        # Scores in Ava, Ben, Cam order. Only Cam's second-place score varies.
        for cam, expected, winner in [(1, (20, 19, 17), "B"), (4, (20, 19, 38), "C")]:
            rows = [(5, 0, cam)] * 4 + [(0, 5, cam)] * 3 + [(0, 2, 5)] * 2
            orders = Counter(
                "".join(
                    "ABC"[i]
                    for i in sorted(range(3), key=row.__getitem__, reverse=True)
                )
                for row in rows
            )
            self.assertEqual(orders, {"ACB": 4, "BCA": 3, "CBA": 2})
            totals = tuple(map(sum, zip(*rows)))
            self.assertEqual(totals, expected)
            finalists = sorted(range(3), key=totals.__getitem__)[-2:]
            votes = Counter("ABC"[max(finalists, key=row.__getitem__)] for row in rows)
            self.assertEqual(votes, {winner: 5, "A": 4})

    def test_post_it_video_and_variation(self):
        # K = Pink and P = Purple. These are possible completions of visible
        # transfers, not claims about rankings hidden under a note.
        video = dict(P=7, GBK=5, BK=2, BGP=2, BP=1, KGP=1, KP=1, K=1)
        self.check(video, dict(P=9, G=8), 3)
        self.assertEqual(
            counts.count(video)[:2],
            [
                (dict(P=7, B=5, G=5, K=3), 0, "K"),
                (dict(P=8, B=5, G=6), 1, "B"),
            ],
        )
        self.assertEqual(matrix(video, "BP")["BP"], (10, 9))
        self.assertEqual([n // 2 + 1 for n in [20, 19, 17, 19]], [11, 10, 9, 10])
        self.assertEqual(round(900 / 17, 1), 52.9)
        self.assertEqual(900 / 20, 45)
        # Two hypothetical completions. K = Pink. Every stack uses three spaces.
        for order, result in (("P", {"P": 12, "G": 8}), ("G", {"P": 9, "G": 11})):
            ballots = dict(PGB=7, GBK=5, BGP=2, BPG=1, KGP=1, KPG=1)
            ballots["BK" + order] = 2
            ballots["KPG" if order == "P" else "KGP"] += 1
            self.assertTrue(all(len(set(row)) == len(row) == 3 for row in ballots))
            self.check(ballots, result, 0)
        variant = dict(P=7, GBK=6, BK=2, BGK=1, BP=1, KGP=1, KP=1, K=1)
        self.assertEqual(counts.count(variant)[1], (dict(P=8, B=4, G=7), 1, "B"))
        self.check(variant, dict(P=9, G=8), 3)

    def test_eleven_ballots(self):
        p = dict(PGY=5, GYP=2, YGP=4)
        self.check(p, dict(P=5, Y=6))
        self.assertEqual(matrix(p, "PGY"), dict(PG=(5, 6), PY=(5, 6), GY=(7, 4)))
        self.check(dict(p, PGY=3, GPY=2), dict(G=7, Y=4))

        # Score vectors are in Purple, Green, Yellow order.
        for rows, scores, final in [
            (
                [(5, (5, 3, 0)), (2, (0, 5, 4)), (4, (0, 2, 5))],
                (25, 33, 28),
                dict(G=7, Y=4),
            ),
            (
                [(5, (5, 1, 0)), (2, (0, 5, 4)), (4, (0, 2, 5))],
                (25, 23, 28),
                dict(P=5, Y=6),
            ),
            (
                [(5, (5, 3, 0)), (2, (0, 5, 4)), (1, (0, 2, 5)), (3, (2, 0, 5))],
                (31, 27, 28),
                dict(P=5, Y=6),
            ),
        ]:
            totals = tuple(sum(n * s[i] for n, s in rows) for i in range(3))
            self.assertEqual(totals, scores)
            pair = sorted(range(3), key=totals.__getitem__)[-2:]
            runoff = Counter()
            for n, s in rows:
                runoff["PGY"[max(pair, key=s.__getitem__)]] += n
            self.assertEqual(runoff, final)

    def test_center_squeeze(self):
        for left, center, right in [(35, 30, 35), (33, 32, 35)]:
            for change in range(center + 1):
                p = dict(LCR=left, RCL=right, CLR=change, CRL=center - change)
                self.assertEqual(
                    results(p), {"C": (dict(L=left + change, R=100 - left - change), 0)}
                )
                self.assertEqual(matrix(p, "CLR")["CL"], (100 - left, left))
                self.assertEqual(matrix(p, "CLR")["CR"], (100 - right, right))
        p = dict(LCR=33, RCL=35, CLR=22, CRL=10)
        self.assertEqual(
            [sum(n * (5, 3, 0)[s.index(c)] for s, n in p.items()) for c in "CLR"],
            [364, 231, 205],
        )
        self.assertEqual(matrix(dict(LCR=36, RCL=34, CLR=30), "CL")["CL"], (64, 36))

    def test_monotonicity(self):
        before = dict(XYZ=6, YZX=6, ZXY=5)
        self.check(before, dict(X=11, Y=6))
        self.check(dict(XYZ=6, YZX=4, YXZ=2, ZXY=5), dict(X=11, Y=6))
        self.assertEqual(
            results(dict(XYZ=7, YZX=5, ZXY=5)),
            {"Y": (dict(X=7, Z=10), 0), "Z": (dict(X=12, Y=5), 0)},
        )
        after = dict(XYZ=8, YZX=4, ZXY=5)
        self.check(after, dict(X=8, Z=9))
        self.assertEqual(
            matrix(before, "XYZ"), dict(XY=(11, 6), XZ=(6, 11), YZ=(12, 5))
        )
        self.assertEqual(matrix(after, "XYZ"), dict(XY=(13, 4), XZ=(8, 9), YZ=(12, 5)))
        self.check(dict(ABC=8, CBA=7, BAC=6), dict(A=14, C=7))
        self.check(dict(ABC=8, CBA=5, BAC=6, ACB=2), dict(A=10, B=11))
        self.check(dict(ABC=74, BCA=48, BAC=24, CAB=54), dict(A=128, B=72))
        self.check(dict(ABC=94, BCA=48, BAC=4, CAB=54), dict(A=98, C=102))
        raised = Counter(counts.BURLINGTON)
        raised.subtract(dict(W=450, WKM=300))
        raised.update(dict(KW=450, KWM=300))
        self.assertEqual(
            counts.count(raised)[0], (dict(K=3732, M=2554, W=2547), 0, "W")
        )
        self.check(dict(raised), dict(K=3927, M=4067), 839)

    def test_majority_denominators(self):
        for rate in range(0, 41, 2):
            active = 1000 - rate * 10
            won = active * 11 // 20
            self.assertEqual(100 * won, 55 * active)
            self.assertEqual(won > 500, rate <= 8)
        self.assertEqual(462 + 378, 1000 - 160)
        self.assertEqual(round(50100 / 840, 2), 59.64)
        self.assertEqual(round(462 / 10, 1), 46.2)
        for won, runner, initial, inactive, shares in [
            (91277, 86044, 188583, 11262, [51.5, 48.4]),
            (18561, 16370, 39322, 4391, [53.1, 47.2]),
        ]:
            self.assertEqual(initial - won - runner, inactive)
            self.assertEqual(
                [round(100 * won / n, 1) for n in (won + runner, initial)], shares
            )
        self.assertEqual(
            [sum(counts.SF.values()), 39322 - sum(counts.SF.values())], [36626, 2696]
        )
        table_one = dict(
            BSM=27070,
            BMS=15478,
            B=11262,
            SBM=34078,
            SMB=3659,
            S=21237,
            MBS=47407,
            MSB=4647,
            M=23733,
        )
        self.assertEqual(sum(table_one.values()), 188583 - 12)
        self.check(table_one, dict(M=91265, S=86044), 11262)
        self.assertEqual(round(100 * 91265 / sum(table_one.values()), 1), 48.4)
        self.assertEqual(39332 - 34931, 4366 + (159 - 124))
        self.assertEqual(round(100 * 18561 / 39332, 1), 47.2)
        self.assertEqual((57 + 38, 72 + 110), (95, 182))
        self.assertEqual(
            [round(100 * x / n, 1) for x, n in [(57, 72), (38, 110), (95, 182)]],
            [79.2, 34.5, 52.2],
        )

    def test_utah_rounds(self):
        active = [9251, 9206, 9151, 8736]
        self.assertEqual([n // 2 + 1 for n in active], [4626, 4604, 4576, 4369])
        for n, exhausted, over in zip(active, [0, 44, 99, 513], [9, 10, 10, 11]):
            self.assertEqual(n + exhausted + over + 37, 9297)
        self.assertEqual(9251 - 8736, 513 + 2)
        self.assertEqual(899 + 751 + 414 + 1, 2065)
        self.assertEqual(4619 + 4117, active[-1])
        self.assertEqual([round(461900 / n, 2) for n in [8736, 9251]], [52.87, 49.93])
        self.assertEqual(9251 // 2 + 1 - 4619, 7)

    def test_clelland_models(self):
        p = counts.ALASKA
        first = counts.count(p)[0][0]
        second = {c: sum(n for s, n in p.items() if s[1:2] == c) for c in "BSM"}
        self.assertEqual(first, dict(B=53810, S=58973, M=75799))
        self.assertEqual(second, dict(B=81456, S=31698, M=19119))
        self.assertEqual(sum(second.values()), 132273)
        self.assertEqual(sum(p.values()) - sum(second.values()), 56309)
        gap = first["M"] - first["B"]
        lead = second["B"] - second["M"]
        self.assertEqual((gap, lead), (21989, 62337))
        self.assertEqual(round(100 * gap / lead, 2), 35.27)
        self.assertEqual(round(1 + 0.36 * 132273 / 188582, 2), 1.25)
        self.assertEqual(round(1 + gap / lead * 132273 / 188582, 3), 1.247)
        self.assertEqual([first[c] * 5 + second[c] for c in "BS"], [350506, 326563])
        self.assertGreater(
            first["B"] * 5 + 1.88 * second["B"], first["S"] * 5 + 4 * second["S"]
        )
        nov = dict(
            B=13950,
            BSM=43072,
            BMS=7477,
            S=22751,
            SBM=42941,
            SMB=3707,
            M=66349,
            MBS=55013,
            MSB=8424,
        )
        pairs = matrix(nov, "MSB")
        self.assertEqual(
            (pairs["MS"], pairs["MB"]), ((137263, 112471), (133493, 107440))
        )
        self.assertEqual(
            [round(100 * pairs[key][0] / sum(pairs[key]), 2) for key in ["MS", "MB"]],
            [54.96, 55.41],
        )

    def test_four_paths(self):
        expected = {
            "red": ("CCC-", 9, 8, 1),
            "blue": ("BBBB", 10, 8, 0),
            "yellow": ("EDC-", 10, 7, 1),
            "green": ("E---", 10, 7, 1),
        }
        for color, (focus, p) in counts.CASES.items():
            trail, a, b, out = expected[color]
            self.assertEqual(sum(p.values()), 18)
            self.check(p, dict(A=a, B=b), out)
            self.assertEqual(
                "".join(counts.top(focus, z) or "-" for z, _, _ in counts.count(p)),
                trail,
            )
        for color, order in (("red", "CDA"), ("yellow", "EDCB")):
            focus, p = counts.CASES[color]
            p = p.copy()
            p[order] = p.pop(focus)
            self.check(p, dict(A=10, B=8))

    def test_change_one_ballot(self):
        focus, original = counts.CASES["red"]
        # The proposed follow-up adds only Purple (A) as a fourth choice.
        for order in ("CDE", "CDA", "CDEA", "CDEAB"):
            p = original.copy()
            p[order] = p.pop(focus)
            inactive = int(order == "CDE")
            self.assertEqual(results(p), {"EDC": (dict(A=10 - inactive, B=8), inactive)})
            trail = [counts.top(order, row) for row, _, _ in counts.count(p)]
            self.assertEqual(trail, ["C", "C", "C", None if inactive else "A"])

    def test_three_slots_and_two_finalists(self):
        for field in ("ABCD", "ABCDE"):
            for finalists in combinations(field, 2):
                # In a field of five, only the six orders of the other three miss both.
                exhausted = sum(
                    counts.top(order, finalists) is None
                    for order in permutations(field, 3)
                )
                self.assertEqual(exhausted, 0 if len(field) == 4 else 6)

    def test_full_ranking_has_a_continuing_choice(self):
        for ranking in permutations("ABCDE"):
            for size in range(1, 6):
                for live in combinations("ABCDE", size):
                    self.assertEqual(counts.top(ranking, live), min(live, key=ranking.index))

    def test_ten_voters(self):
        p = Counter("ABC ACD ADC BAD BDC CAB CBA CDA DBC DCA".split())
        self.assertEqual(
            results(p),
            {
                "BC": (dict(A=6, D=4), 0),
                "BD": (dict(A=4, C=6), 0),
                "DA": (dict(B=4, C=6), 0),
                "DB": (dict(A=4, C=6), 0),
            },
        )

    def test_limit(self):
        for extra in range(3):
            p = {
                "ABC": 9,
                "BCA": 7,
                "CAB": 3,
                "CDE": 2 - extra,
                "CDEB": extra,
                "DBA": 3,
                "EBA": 1,
            }
            self.assertEqual(results(p), {"EDC": (dict(A=12, B=11 + extra), 2 - extra)})
            if extra != 1:
                self.check(p, dict(A=12, B=11 + extra), 2 - extra)

    def test_precincts(self):
        n = Counter(ABC=6, BAC=4, CBA=3)
        s = Counter(ABC=3, BAC=1, BCA=3, CBA=6)
        self.check(n, dict(A=6, B=7))
        self.check(s, dict(B=7, C=6))
        self.check(n + s, dict(A=14, C=12))
        self.check(dict(ABC=9, BCA=8, CBA=9), dict(A=9, C=17))
        self.assertEqual(
            results(n + s + Counter(BAC=2)),
            {"A": (dict(B=19, C=9), 0), "C": (dict(A=9, B=19), 0)},
        )
        for p, ab, ac, bc, stars in [
            (n, (6, 7), (10, 3), (10, 3), [42, 47, 15]),
            (s, (3, 10), (4, 9), (7, 6), [18, 47, 39]),
            (n + s, (9, 17), (14, 12), (17, 9), [60, 94, 54]),
        ]:
            self.assertEqual(matrix(p), dict(AB=ab, AC=ac, BC=bc))
            self.assertEqual(
                [
                    sum(n * (5, 3, 0)[order.index(c)] for order, n in p.items())
                    for c in "ABC"
                ],
                stars,
            )

    def test_ranked_pairs(self):
        n = Counter(ABC=40, ACB=12, BCA=34, CAB=14)
        s = Counter(ABC=27, ACB=10, BCA=41, CAB=22)
        self.assertEqual(matrix(n), dict(AB=(66, 34), AC=(52, 48), BC=(74, 26)))
        self.assertEqual(matrix(s), dict(AB=(59, 41), AC=(37, 63), BC=(68, 32)))
        self.assertEqual(matrix(n + s), dict(AB=(125, 75), AC=(89, 111), BC=(142, 58)))
        e = Counter(ABCD=3, BCAD=2, CABD=2)
        w = Counter(ADCB=3, DCAB=2, CADB=2)
        for p, seq in ((n + s, "ABC"), (e, "ABC"), (w, "ADC")):
            self.assertEqual(
                [a > b for a, b in matrix(p, seq).values()], [True, False, True]
            )
            ab, ac, bc = [abs(a - b) for a, b in matrix(p, seq).values()]
            self.assertGreater(min(ab, bc), ac)
        self.assertEqual(
            list(matrix(e + w, "CABD").values())[:3], [(8, 6), (9, 5), (9, 5)]
        )

    def test_smith(self):
        for x, y, z, m, k, loss, win, absent in [
            (18, 24, 15, 4, 10, (38, 19), (29, 28), (29, 18)),
            (12, 17, 11, 2, 7, (27, 13), (21, 19), (21, 12)),
            (9, 12, 8, 2, 5, (19, 10), (15, 14), (15, 9)),
        ]:
            p = dict(ABC=x, BCA=y, CAB=z)
            self.check(p, dict(A=x + z, B=y))
            self.check(dict(p, BCA=y - m, CBA=m), dict(B=loss[0], C=loss[1]))
            self.check(dict(p, BCA=y - k, ABC=x + k), dict(C=win[0], A=win[1]))
            self.check(dict(p, BCA=y - k), dict(C=absent[0], A=absent[1]))
            self.check({s[::-1]: n for s, n in p.items()}, dict(A=y + z, C=x))
            self.assertEqual(matrix(p)["AC"], (x, y + z))
        self.check(dict(ABC=5, BCA=7, CAB=7), dict(B=12, C=7))
        self.check(dict(ABC=4, BCA=7, CAB=8), dict(B=11, C=8))
        self.check(dict(ABC=9, BCA=10), dict(A=9, B=10, C=0))

    def test_profiles(self):
        p = counts.ALASKA
        self.check(p, dict(M=91266, S=86026), 11290)
        self.assertEqual(
            matrix(p, "BMS"),
            dict(BM=(87859, 79451), BS=(101217, 63618), MS=(91266, 86026)),
        )
        self.check(dict(p, S=15272, MS=6000), dict(B=87859, M=85451), 15272)
        self.check(dict(p, SBM=28885, BSM=32217), dict(B=87859, M=79451), 21272)
        q = dict(p, BSM=32217, MSB=9809)
        self.check(q, dict(B=93023, M=84615), 21272)
        for ab, old in matrix(p, "BMS").items():
            a, b = matrix(q, "BMS")[ab]
            self.assertEqual(a - b, old[0] - old[1])
        self.check(counts.BURLINGTON, dict(K=4314, W=4064), 455)
        self.assertEqual(
            matrix(counts.BURLINGTON, "MKW"),
            dict(MK=(4067, 3477), MW=(4597, 3668), KW=(4314, 4064)),
        )
        self.check(counts.SF, dict(E=16370, M=18561), 1695)
        self.check(dict(counts.SF, ENM=2516, NEM=3051), dict(E=17369, N=17363), 1894)

    def test_stars(self):
        self.assertEqual(
            counts.star(1),
            (dict(B=350506, S=421657, M=455471), ["M", "S"], (91266, 86026)),
        )
        self.assertEqual(
            counts.star(2),
            (dict(B=431962, S=421657, M=455471), ["M", "B"], (79451, 87859)),
        )
        self.assertEqual(
            [sum(row) for row in [(5, 5, 1, 4, 0), (4, 0, 4, 4, 0)]], [15, 12]
        )

    def test_reports(self):
        self.assertEqual(296077 - 6453, 134184 + 132013 + 16552 + 6875)
        self.assertEqual(16552 + 6875 - 4747 - 10427, 8253)
        self.assertEqual(138931 + 142440, 289624 - 8253)
        self.assertEqual(
            [
                round(100 * num / den, 2)
                for num, den in [
                    (8253, 23427),
                    (8253, 289624),
                    (14706, 296077),
                    (142440, 281371),
                    (142440, 289624),
                    (91266, 177292),
                    (91266, 188582),
                ]
            ],
            [35.23, 2.85, 4.97, 50.62, 49.18, 51.48, 48.40],
        )
        self.assertEqual(22 + 3181 + 20676, 36 + 4019 + 78 + 9890 + 9856)
        self.assertEqual(49583 - 49337, 11 + 198 + 37)
        self.assertEqual(round((1347 / 223837) / (1062 / 1294721), 2), 7.34)


class Links(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.ids, self.paths, self.headings = [], [], 0
        self.feed(path.read_text())

    def handle_starttag(self, tag, attrs):
        self.headings += tag == "h1"
        for attr, value in attrs:
            if attr == "id":
                self.ids.append(value)
            if attr in ("src", "href"):
                self.paths.append(value)


class Site(unittest.TestCase):
    def test_all_internal_links_and_fragments(self):
        root = Path(__file__).parent / "docs"
        pages = {f.name: Links(f) for f in root.glob("*.html")}
        self.assertEqual(
            set(pages) - {"index.html"},
            {p.stem + ".html" for p in (root.parent / "guides").glob("*.md")},
        )
        for name, page in pages.items():
            self.assertEqual(page.headings, 1, name)
            self.assertEqual(len(page.ids), len(set(page.ids)), name)
            if name != "index.html":
                self.assertIn(name, pages["index.html"].paths)
            for href in page.paths:
                url = urlsplit(href)
                if url.scheme:
                    self.assertEqual(url.scheme, "https", href)
                    continue
                self.assertTrue((root / (url.path or name)).is_file(), (name, href))
                if url.fragment:
                    self.assertIn(
                        url.fragment, pages[url.path or name].ids, (name, href)
                    )
            html = (root / name).read_text()
            self.assertNotIn("<!-- trace", html)
            for widget in (root.parent / "web").glob("*.html"):
                self.assertNotIn(f"<!-- {widget.stem} -->", html)
        self.assertIn("https://youtu.be/Vte4nly_Neg", pages["post-its.html"].paths)
        lesson = (root / "post-it-follow-up.html").read_text()
        self.assertIn("post-it-follow-up.mp4", pages["post-it-follow-up.html"].paths)
        self.assertEqual(lesson.count("data-pick="), 2)
        for text in ("Blue → Pink → Gold → Purple", "Purple 9 · Green 8", "Purple 10 · Green 8"):
            self.assertIn(text, lesson)
        for ext in ("vtt", "jpg", "txt"):
            self.assertTrue((root / ("post-it-follow-up." + ext)).stat().st_size)
        for content in (lesson, (root / "post-it-follow-up.vtt").read_text(),
                        (root / "post-it-follow-up.txt").read_text()):
            self.assertNotRegex(content, r"\b(Ava|Ben|Cam|Dee|Eli)\b")
        example = (root / "exhaustion.html").read_text()
        self.assertNotIn("<!-- ballot-paths -->", example)
        for order in ("CDE", "CDA", "CDEA", "CDEAB"):
            self.assertIn(f'data-pick="{order}"', example)
            self.assertIn(f'data-rule="{order}"', example)
        for file in ["name.html", "index.html"]:
            self.assertIn("https://bettervoting.com/jxq634/results", pages[file].paths)


if __name__ == "__main__":
    unittest.main()
