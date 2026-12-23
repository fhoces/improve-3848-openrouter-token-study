"""Added by the second check, not deciding: reads the bars of the paper's Figure 2 (weekly tokens: closed, Chinese open-weight,
other open-weight) from the image on page 6 of the PDF and compares them with our weekly counts, every model outside the 50 largest included.
It answers: are the public counts the same quantity as the paper's? Does the paper's own open-weight share lie between our two bounds?
usage: 05_figure2.py <fig2.png> <weekly_shares.tsv> <counts.json> <model_list.tsv> <out folder>"""
import sys, os, csv, json, datetime as dt
import numpy as np
from collections import defaultdict
from PIL import Image
im = np.asarray(Image.open(sys.argv[1]).convert("RGB")).astype(int)
ours = {r["week_start"]: r for r in csv.DictReader(open(sys.argv[2]), delimiter="\t")}
COL = {"closed": (229, 87, 86), "china": (244, 132, 25), "row": (113, 183, 179)}
M = {k: np.abs(im - np.array(c)).sum(-1) < 40 for k, c in COL.items()}
for k in M: M[k][:, 2300:] = False                      # the legend
bars = np.where((M["closed"] | M["china"] | M["row"]).sum(0) > 0)[0]; x0, x1 = bars.min(), bars.max() + 1
g = np.where((np.abs(im[:1160, x0 + 4:x0 + 42] - im[5, 5]).sum(-1) > 15).mean(1) > .9)[0]
g = [a.mean() for a in np.split(g, np.where(np.diff(g) > 2)[0] + 1)][:16]   # the grid lines of 8.0 down to 0.5 trillion
step = np.diff(g); assert len(g) == 16 and step.max() - step.min() < 4, "the grid lines were not found"
unit = 0.5 / step.mean(); zero = g[0] + 8 / unit                     # trillions of tokens per pixel; the line of zero
print("one pixel is %.4f trillion tokens" % unit)
n, w = 57, (x1 - x0) / 57                                             # weeks from 28 October 2024 to 24 November 2025
F = {}
for i in range(1, n):                                                 # the first bar is a part of a week: not read
    c = slice(int(x0 + w * i + w * .3), int(x0 + w * i + w * .7)); top = {}
    for k in M:
        y = np.where(M[k][:int(zero) - 4, c].mean(1) > .5)[0]; top[k] = (zero - y.min()) * unit if len(y) else np.nan
    if np.isnan(top["china"]): top["china"] = top["row"]              # band thinner than a few pixels
    F[str(dt.date(2024, 10, 28) + dt.timedelta(7 * i))] = (top["closed"], top["china"], top["row"])
cols = ("total", "open", "open_other_than_China")
rows = []
for d, (t, o, r) in F.items():
    q = ours.get(d)
    rows.append([d, t, o / t, (o - r) / t] + ([float(q["tokens_total"]) / 1e12] + [float(q[k]) for k in ("open", "open_if_other_closed", "open_if_other_open")] if q else [np.nan] * 5))
with open(os.path.join(sys.argv[5], "figure2_against_ours.tsv"), "w") as f:
    f.write("week_start\tfigure2_total_trillions\tfigure2_open\tfigure2_open_China\tours_total_trillions\tours_open\tours_open_if_other_closed\tours_open_if_other_open\n")
    for r in rows: f.write("\t".join([r[0]] + ["" if np.isnan(v) else f"{v:.4f}" for v in r[1:8]]) + "\n")
A = np.array([r[1:8] for r in rows if not np.isnan(r[4])]); D = [r[0] for r in rows if not np.isnan(r[4])]
gap = ("2025-06-09", "2025-07-14")                                    # the public counts miss one day of each of these weeks
ok = np.array([d not in gap for d in D]); rel = abs(A[:, 3] / A[:, 0] - 1)
print("weeks compared", len(D), "; weekly total, difference: median %.2f percent, largest %.2f; the two weeks with a missing day: %s" % (100 * np.median(rel[ok]), 100 * rel[ok].max(), ", ".join("%.1f" % (100 * v) for v in rel[~ok])))
dif = abs(A[:, 1] - A[:, 4]); print("open-weight share, difference: median %.2f points, largest %.2f, correlation %.3f" % (100 * np.median(dif), 100 * dif.max(), np.corrcoef(A[:, 1], A[:, 4])[0, 1]))
print("weeks in which the figure's share lies between our two bounds (a pixel allowed): %d of %d" % (((A[:, 1] >= A[:, 5] - 2 * unit / A[:, 0]) & (A[:, 1] <= A[:, 6] + 2 * unit / A[:, 0])).sum(), len(D)))
print("last four weeks: figure 2 %.4f, ours %.4f, bounds %.4f and %.4f" % (A[-4:, 1].mean(), A[-4:, 4].mean(), A[-4:, 5].mean(), A[-4:, 6].mean()))
print("September to November: figure 2 %.4f, ours %.4f" % (A[-13:, 1].mean(), A[-13:, 4].mean()))
print("weeks at or above one-third in figure 2:", ", ".join(d for d, v in zip(D, A[:, 1]) if v >= 1 / 3), "; highest %.3f; highest Chinese share %.3f" % (A[:, 1].max(), A[:, 2].max()))
B = np.array([r[2:4] for r in rows]); print("mean of the 56 full weeks: Chinese %.3f, other open-weight %.3f" % (B[:, 1].mean(), (B[:, 0] - B[:, 1]).mean()))

# Table 1 is exceeded for Z.AI: does the paper count GLM 4.6 as open-weight? Named open-weight tokens can only be a part of the figure's.
cls = {r["model"]: r for r in csv.DictReader(open(sys.argv[4]), delimiter="\t")}; W = defaultdict(lambda: defaultdict(float)); T = defaultdict(float)
for r in json.load(open(sys.argv[3]))["data"]:
    if r["date"] > "2025-11-30": continue
    d = dt.date.fromisoformat(r["date"]); m = r["model_permaslug"].split(":")[0]; t = int(r["total_tokens"]) / 1e12
    W[str(d - dt.timedelta(d.weekday()))][m] += t; T[m] += t
o = sorted((m for m in T if m != "other" and cls[m]["weights"] == "open"), key=lambda m: -T[m])
print("tokens of 'other', 1 January to 30 November 2025: %.1f percent of all" % (100 * T["other"] / sum(T.values())))
print("GLM 4.6: %.2f trillion, rank %d of the open-weight models; Z.AI %.2f with it, %.2f without it" % (T["z-ai/glm-4.6"], o.index("z-ai/glm-4.6") + 1, sum(T[m] for m in o if m.startswith("z-ai/")), sum(T[m] for m in o if m.startswith("z-ai/") and m != "z-ai/glm-4.6")))
last = [k for k in D if k >= "2025-09-29"]; named = lambda k, out=(): sum(t for m, t in W[k].items() if m != "other" and m not in out and cls[m]["weights"] == "open")
for lab, out in (("GLM 4.6 open", ()), ("GLM 4.6 closed", ("z-ai/glm-4.6",))):
    v = [(F[k][1] - named(k, out)) / W[k]["other"] for k in last]
    s = [named(k, out) / sum(t for m, t in W[k].items() if m != "other") for k in D[-4:]]
    print(f"{lab}: share of 'other' that would have to be open-weight to give figure 2, October and November: {min(v):.2f} to {max(v):.2f}; our main number would be {np.mean(s):.4f}")
v = [(F[k][1] - named(k)) / W[k]["other"] for k in D if "2025-07-28" <= k < "2025-09-29"]; print(f"the same for August and September, before GLM 4.6: {min(v):.2f} to {max(v):.2f}")
