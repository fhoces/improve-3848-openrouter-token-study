"""Reads the two boundaries of Figure 1 (Chinese open-weight; all open-weight) from the image in the paper's PDF, at each Monday.
The plot area runs from Monday 28 October 2024 (left edge) to Monday 24 November 2025 (right edge); this is checked on the
drawn month ticks. usage: 03_figure1.py <fig1.png> <weekly_shares.tsv> <out folder>"""
import sys, csv, os, datetime as dt
import numpy as np
from PIL import Image
im = np.asarray(Image.open(sys.argv[1]).convert("RGB")).astype(int)
ours = {r["week_start"]: r for r in csv.DictReader(open(sys.argv[2]), delimiter="\t")}
COL = {"china": (129, 172, 243), "row": (97, 142, 238), "closed": (64, 85, 177)}
near = lambda px, c: np.abs(px - np.array(c)).sum(-1) < 24
mid = near(im, COL["china"]) | near(im, COL["row"]) | near(im, COL["closed"])
cols = np.where(mid.sum(0) > 400)[0]; x0, x1 = cols.min(), cols.max()
rows = np.where(mid.sum(1) > 900)[0]; y1, y0 = rows.min(), rows.max()      # top (100 percent) and bottom (0 percent)
L, R = dt.date(2024, 10, 28), dt.date(2025, 11, 24)
X = lambda d: x0 + (x1 - x0) * (d - L).days / (R - L).days
print("plot area", x0, x1, y1, y0)
strip = im[y0 + 6:y0 + 9, x0 - 3:x1 + 3].sum((0, 2)); t = np.where(strip < strip.max() - 900)[0] + x0 - 3
g = np.split(t, np.where(np.diff(t) > 2)[0] + 1); g = [float(np.mean(a)) for a in g if len(a)]
want = [dt.date(2024, 11, 1), dt.date(2025, 1, 1), dt.date(2025, 3, 1), dt.date(2025, 5, 1), dt.date(2025, 7, 1), dt.date(2025, 9, 1), dt.date(2025, 11, 1)]
print("month ticks, drawn:", [round(a, 1) for a in g], "expected:", [round(X(d), 1) for d in want])


def read(x, step=0):
    v = []
    for c in range(int(round(x)) - 1, int(round(x)) + 2):
        if not x0 <= c <= x1: continue
        p = im[y1:y0 + 1, c]; ch, rw = near(p, COL["china"]).sum(), near(p, COL["row"]).sum()
        if ch + rw + near(p, COL["closed"]).sum() > 0.8 * len(p): v.append((ch / len(p), (ch + rw) / len(p)))
    if v: return np.mean(v, 0)
    if step: return (np.nan, np.nan)                    # a dashed line or a label covers the week: read both sides of it
    s = [w for w in (read(x - 6, 1), read(x + 6, 1)) if not np.isnan(w[0])]
    return np.mean(s, 0) if s else (np.nan, np.nan)


out, d = [], L
while d <= R:
    a, b = read(X(d)); o = ours.get(str(d))
    out.append((d, a, b, float(o["open_China"]) if o else np.nan, float(o["open"]) if o else np.nan)); d += dt.timedelta(days=7)
with open(os.path.join(sys.argv[3], "figure1_against_ours.tsv"), "w") as f:
    f.write("week_start\tfigure_open_China\tfigure_open\tours_open_China\tours_open\n" + "".join("\t".join([str(r[0])] + ["" if np.isnan(v) else f"{v:.4f}" for v in r[1:]]) + "\n" for r in out))
A = np.array([r[1:] for r in out], float); has = ~np.isnan(A).any(1)
print("weeks in the figure", len(out), "read", int((~np.isnan(A[:, 1])).sum()), "compared", int(has.sum()))
print("figure, mean of all weeks: China %.4f open %.4f RoW %.4f" % (np.nanmean(A[:, 0]), np.nanmean(A[:, 1]), np.nanmean(A[:, 1] - A[:, 0])))
print("figure, last four weeks: open %.4f; ours %.4f" % (np.nanmean(A[-4:, 1]), np.nanmean(A[-4:, 3])))
print("compared weeks: figure China %.4f open %.4f; ours China %.4f open %.4f" % tuple(A[has].mean(0)))
print("median absolute difference, open %.4f, China %.4f; correlation open %.3f, China %.3f" % (np.median(abs(A[has, 1] - A[has, 3])), np.median(abs(A[has, 0] - A[has, 2])), np.corrcoef(A[has, 1], A[has, 3])[0, 1], np.corrcoef(A[has, 0], A[has, 2])[0, 1]))
