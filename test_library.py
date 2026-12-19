"""Check published examples, generated pages and local links. Run after build.py."""

from collections import Counter
from html.parser import HTMLParser
from itertools import combinations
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
        alt = {"ABC": 4, "BAC": 3, "CBA": 2}
        self.check(alt, dict(A=4, B=5))
        self.assertEqual(matrix(alt)["BC"], (7, 2))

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
            self.assertNotIn("<!-- trace", (root / name).read_text())


if __name__ == "__main__":
    unittest.main()
