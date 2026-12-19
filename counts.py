"""Reproduce the library's examples with grouped rankings. No real ballots or tie-breaker."""

NAMES = dict(A="Ava", B="Ben", C="Cam", D="Dee", E="Eli")
BASE = {"ABC": 6, "BCA": 5, "CAB": 4, "DBA": 2, "EBA": 1}
# Each row carries one highlighted ballot. The other 17 have three valid ranks.
CASES = {
    "red": ("CDE", {**BASE, "CAB": 3, "CDE": 1}),
    "blue": ("BCA", BASE),
    "yellow": ("EDC", {"ABC": 6, "BCA": 5, "CAB": 4, "DBA": 2, "EDC": 1}),
    "green": ("E", {"ABC": 6, "BCA": 5, "CAB": 4, "DBA": 2, "E": 1}),
}
# Published aggregates. See guides/alaska.md and guides/reversals.md for sources.
ALASKA = {
    "BSM": 27053,
    "BMS": 15467,
    "B": 11290,
    "SBM": 34049,
    "SMB": 3652,
    "S": 21272,
    "MBS": 47407,
    "MSB": 4645,
    "M": 23747,
}
BURLINGTON = {
    "KMW": 2043,
    "KWM": 371,
    "K": 568,
    "MKW": 1332,
    "MWK": 767,
    "M": 455,
    "WKM": 495,
    "WMK": 1513,
    "W": 1289,
}
SF = {
    "EMN": 5237,
    "ENM": 3316,
    "E": 5566,
    "MEN": 4050,
    "MNE": 5708,
    "M": 1894,
    "NEM": 2251,
    "NME": 6909,
    "N": 1695,
}


def top(ranking, continuing):
    return next((c for c in ranking if c in continuing), None)


def count(groups):
    """Single elimination. Stop at a strict majority of active votes."""
    live = sorted(set("".join(groups)))
    rounds = []
    while live:
        tally = dict.fromkeys(live, 0)
        inactive = 0
        for order, number in groups.items():
            choice = top(order, live)
            if choice is None:
                inactive += number
            else:
                tally[choice] += number
        if 2 * max(tally.values()) > sum(tally.values()):
            rounds.append((tally, inactive, None))
            return rounds
        lowest = [c for c in live if tally[c] == min(tally.values())]
        if len(lowest) != 1:
            raise ValueError("Tied elimination outside the examples")
        rounds.append((tally, inactive, lowest[0]))
        live.remove(lowest[0])


def pair(groups, a, b):
    """Ranked names outrank omitted ones. Two omissions express no preference."""
    return tuple(
        sum(n for order, n in groups.items() if top(order, (a, b)) == c) for c in (a, b)
    )


def star(second_b):
    """Hypothetical stars. Two omitted names both score zero."""
    totals = dict.fromkeys("BSM", 0)
    for order, n in ALASKA.items():
        totals[order[0]] += 5 * n
        if len(order) > 1:
            totals[order[1]] += n * (second_b if order[1] == "B" else 4)
    finalists = sorted(totals, key=totals.get, reverse=True)[:2]
    return totals, finalists, pair(ALASKA, *finalists)


if __name__ == "__main__":
    for key, (focus, profile) in CASES.items():
        print(key, profile)
        for tally, out, last in count(profile):
            print(tally, "inactive", out, "ballot", top(focus, tally))
    for group, letters in [(ALASKA, "BSM"), (BURLINGTON, "MKW"), (SF, "EMN")]:
        print(count(group))
        print(
            {
                a + b: pair(group, a, b)
                for i, a in enumerate(letters)
                for b in letters[i + 1 :]
            }
        )
    print("SF change", count({**SF, "ENM": 2516, "NEM": 3051}))
    print("Two possible STAR counts", star(1), star(2))
