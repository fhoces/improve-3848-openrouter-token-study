"""Diagnostics after the main number, not deciding: do variants of our weekly series follow the drawn curve more closely?
usage: 04_diagnostics.py <counts.json> <model_list.tsv> <figure1_against_ours.tsv>"""
import sys, os, csv, importlib.util, datetime as dt
import numpy as np
s = importlib.util.spec_from_file_location("s", os.path.join(os.path.dirname(os.path.abspath(__file__)), "02_shares.py")); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
rows, cls = m.load(sys.argv[1]), m.classes(sys.argv[2])
fig = {dt.date.fromisoformat(r["week_start"]): (float(r["figure_open_China"]), float(r["figure_open"])) for r in csv.DictReader(open(sys.argv[3]), delimiter="\t") if r["figure_open"]}
for name, w, oth in (("as computed", m.weekly(rows, cls), "split"), ("other closed", m.weekly(rows, cls), "closed"),
                     ("free models left out", m.weekly(rows, cls, drop_free=True), "split"), ("free left out, other closed", m.weekly(rows, cls, drop_free=True), "closed")):
    for shift in (0, 7):
        k = [d for d in w if d + dt.timedelta(days=shift) in fig]
        a = np.array([[fig[d + dt.timedelta(days=shift)][i] for i in (0, 1)] + [m.share(w[d], "open China", oth), m.share(w[d], "open", oth)] for d in k])
        print(f"{name}, curve read {shift} days later: weeks {len(k)}; median abs diff open {np.median(abs(a[:,1]-a[:,3])):.4f} China {np.median(abs(a[:,0]-a[:,2])):.4f}; "
              f"correlation open {np.corrcoef(a[:,1],a[:,3])[0,1]:.3f} China {np.corrcoef(a[:,0],a[:,2])[0,1]:.3f}; means curve {a[:,1].mean():.4f} ours {a[:,3].mean():.4f}; last four {a[-4:,1].mean():.4f} {a[-4:,3].mean():.4f}")

# the widest classification the counts allow: every unknown (other, cover names, doubtful closed models) counted as open
top = dict(cls)
for r in csv.DictReader(open(sys.argv[2]), delimiter="\t"):
    if r["doubtful"] == "yes" or r["model"].startswith("openrouter/"): top[r["model"]] = "open RoW"
W = m.weekly(rows, top)
print(f"every unknown counted as open, four weeks of November: {m.mean(W, m.LAST4, other='open'):.4f}")
F = m.weekly(rows, cls, drop_free=True)
print(f"free left out, other open, four weeks of November: {m.mean(F, m.LAST4, other='open'):.4f}")
w = m.weekly(rows, cls)
print("weeks at or above 32.0 percent:", ", ".join(str(d) for d in w if m.share(w[d]) >= 0.32))
# the printed averages cover November 2024 on; our weeks start in January. Early weeks taken from the drawn curve
early = [v for d, v in fig.items() if dt.date(2024, 11, 4) <= d < min(w)]
for name, key, e in (("Chinese open-weight, printed 0.130", "open China", [v[0] for v in early]), ("other open-weight, printed 0.137", "open RoW", [v[1] - v[0] for v in early])):
    miss = 9; est = np.mean(e) * miss
    for oth in ("closed", "split"):
        print(f"{name}: ours with {miss} early weeks at the curve's mean, 'other' {'in the total' if oth == 'closed' else 'left out'}: {(sum(m.share(x, key, oth) for x in w.values()) + est) / (len(w) + miss):.4f}")
