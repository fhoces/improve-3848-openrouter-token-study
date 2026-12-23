"""Runs 02_shares.py on counts MADE UP, FOR EXECUTION ONLY, with known shares. Writes passed or failed, never a number."""
import json, os, sys, tempfile, datetime as dt, importlib.util
here = os.path.dirname(os.path.abspath(__file__))
s = importlib.util.spec_from_file_location("s", os.path.join(here, "..", "code", "02_shares.py")); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
t = tempfile.mkdtemp(); d, rows = dt.date(2025, 1, 1), []
while d <= dt.date(2025, 12, 31):
    late = dt.date(2025, 11, 3) <= d <= dt.date(2025, 11, 30)
    a = 40 if late else 10
    for n, v in (("a/x:free", a // 2), ("a/x", a // 2), ("b/y", 10), ("c/z", 150 - a), ("other", 40)):
        rows.append({"date": str(d), "model_permaslug": n, "total_tokens": str(v)})
    d += dt.timedelta(days=1)
json.dump({"data": rows}, open(t + "/c.json", "w"))
open(t + "/m.tsv", "w").write("model\tweights\torigin\tdoubtful\na/x\topen\tChina\tno\nb/y\topen\tRoW\tyes\nc/z\tclosed\tRoW\tno\n")
r = dict(m.main(t + "/c.json", t + "/m.tsv", t)); near = lambda k, v: abs(r[k] - v) < 1e-9
T = {"planted share comes back": near("main: mean of the four weeks of 3 to 30 November 2025", 50 / 160),
     "bounds": near("bound: other all closed", 50 / 200) and near("bound: other all open", 90 / 200),
     "free models dropped": near("variant: free models left out", 30 / 140),
     "first weeks": near("variant: first four weeks of the counts", 20 / 160),
     "switch": near("switch: the eight doubtful models flipped", 40 / 160),
     "47 full weeks, first 6 January, last 24 November": (lambda L: len(L) == 48 and L[1][:10] == "2025-01-06" and L[-1][:10] == "2025-11-24")(open(t + "/weekly_shares.tsv").read().splitlines())}
open(os.path.join(here, "RESULT.txt"), "w").write("Counts MADE UP, FOR EXECUTION ONLY\n" + "".join(f"{k}: {'passed' if v else 'failed'}\n" for k, v in T.items()))
