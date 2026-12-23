"""Weekly token shares by class from the daily counts, and the main number with its bounds and variants.
usage: 02_shares.py <counts.json> <model_list.tsv> <out folder>
Counts: {"data": [{"date", "model_permaslug", "total_tokens"}]}, the 50 largest models of each day and a line "other"."""
import json, sys, csv, os, datetime as dt
from collections import defaultdict

END = dt.date(2025, 11, 30)                       # last day of the paper's window
LAST4 = (dt.date(2025, 11, 3), dt.date(2025, 11, 24))   # first days of the four weeks that give the main number
AUTUMN = (dt.date(2025, 9, 1), dt.date(2025, 11, 24))


def load(path):
    return [(dt.date.fromisoformat(r["date"][:10]), r["model_permaslug"], int(r["total_tokens"]))
            for r in json.load(open(path))["data"]]


def classes(path, flip=()):
    out = {}
    for r in csv.DictReader(open(path), delimiter="\t"):
        k = r["weights"]
        if r["model"] in flip or (r["doubtful"] == "yes" and "doubtful" in flip):
            k = "open" if k == "closed" else "closed"
        out[r["model"]] = ("open China" if r["origin"] == "China" else "open RoW") if k == "open" else \
                          ("closed China" if r["origin"] == "China" else "closed RoW")
    return out


def weekly(rows, cls, drop_free=False, count_models=False):
    w = defaultdict(lambda: defaultdict(int))
    first = min(r[0] for r in rows)
    for d, m, t in rows:
        monday = d - dt.timedelta(days=d.weekday())
        if monday < first or monday + dt.timedelta(days=6) > END:
            continue                              # full weeks inside the window only
        if drop_free and m.endswith(":free"):
            continue
        k = "other" if m == "other" else cls[m.split(":")[0]]
        if count_models and k == "other":
            continue
        w[monday][k] += 1 if count_models else t
    return dict(sorted(w.items()))


def share(x, key="open", other="split"):
    o = sum(v for k, v in x.items() if k.startswith(key))
    named = sum(v for k, v in x.items() if k != "other")
    rest = x.get("other", 0)
    if other == "split":
        return o / named
    return (o + (rest if other == "open" else 0)) / (named + rest)


def mean(w, span, **k):
    v = [share(x, **k) for m, x in w.items() if span[0] <= m <= span[1]]
    return sum(v) / len(v)


def main(counts, models, out):
    rows, cls = load(counts), classes(models)
    w = weekly(rows, cls)
    allw = (min(w), max(w))
    with open(os.path.join(out, "weekly_shares.tsv"), "w") as f:
        f.write("week_start\ttokens_total\tother_share\topen_China\topen_RoW\tclosed_RoW\tclosed_China\topen\topen_if_other_closed\topen_if_other_open\n")
        for m, x in w.items():
            tot = sum(x.values())
            f.write("\t".join([str(m), str(tot), f"{x.get('other', 0) / tot:.4f}"] +
                              [f"{share(x, k):.4f}" for k in ("open China", "open RoW", "closed RoW", "closed China", "open")] +
                              [f"{share(x, other='closed'):.4f}", f"{share(x, other='open'):.4f}"]) + "\n")
    res = [("main: mean of the four weeks of 3 to 30 November 2025", mean(w, LAST4)),
           ("bound: other all closed", mean(w, LAST4, other="closed")),
           ("bound: other all open", mean(w, LAST4, other="open")),
           ("reading: September to November 2025", mean(w, AUTUMN)),
           ("reading: highest week", max(share(x) for x in w.values())),
           ("variant: free models left out", mean(weekly(rows, cls, drop_free=True), LAST4)),
           ("variant: whole window from January 2025", mean(w, allw)),
           ("variant: share of models, not tokens", mean(weekly(rows, cls, count_models=True), LAST4)),
           ("variant: first four weeks of the counts", mean(w, (allw[0], allw[0] + dt.timedelta(days=21)))),
           ("switch: the eight doubtful models flipped", mean(weekly(rows, classes(models, ("doubtful",))), LAST4)),
           ("switch: models under a cover name counted as open", mean(weekly(rows, {k: ("open RoW" if k.startswith("openrouter/") else v) for k, v in cls.items()}), LAST4))]
    res += [(f"whole window, {k}", mean(w, allw, key=k)) for k in ("open China", "open RoW", "closed RoW", "closed China")]
    res += [(f"whole window, {k}, other in the total", mean(w, allw, key=k, other="closed")) for k in ("open China", "open RoW", "closed RoW", "closed China")]
    res += [("highest week, open China", max(share(x, "open China") for x in w.values())),
            ("share of 'other' in the four weeks", sum(x["other"] / sum(x.values()) for m, x in w.items() if m >= LAST4[0]) / 4)]
    with open(os.path.join(out, "results.tsv"), "w") as f:
        f.write("number\tshare\n" + "".join(f"{a}\t{b:.4f}\n" for a, b in res))
    by = defaultdict(int)
    for d, m, t in rows:
        if d <= END and m != "other" and cls[m.split(":")[0]].startswith("open"):
            by[m.split("/")[0]] += t
    with open(os.path.join(out, "tokens_by_maker_open.tsv"), "w") as f:
        f.write("maker\ttrillion_tokens\n" + "".join(f"{a}\t{b / 1e12:.2f}\n" for a, b in sorted(by.items(), key=lambda x: -x[1])))
    return res


if __name__ == "__main__":
    for a, b in main(*sys.argv[1:4]):
        print(f"{b:.4f}  {a}")
