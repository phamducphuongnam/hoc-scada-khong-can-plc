"""python3 check.py 3_exercise.py     Runs a report() with and without the power loss. Both must count every bottle."""
import runpy
import sys

from line import ORDERS, run

report = runpy.run_path(sys.argv[1])["report"]
_, start, end, ordered = ORDERS[1]
# What really happened, worked out without the counters: seconds running minus 30 s of jam; every 25th bottle rejected.
before = ORDERS[0][2] - ORDERS[0][1]
filled = end - start - 30
rejected = (before + filled) // 25 - before // 25
want = ("A-102", ordered, filled, rejected, filled - rejected)
bad = 0
for name, loss in (("normal run", None), ("power loss at 700 s", 700), ("power loss at 401 s", 401), ("power loss at 960 s", 960)):
    got = report(run(loss))
    ok = got == want
    bad += not ok
    print("PASS" if ok else "FAIL", name, "" if ok else f"- got filled {got[2]}, good {got[4]}; really filled {want[2]}, good {want[4]}")
sys.exit(bool(bad))
