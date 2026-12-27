"""Your turn. The PLC loses power at second 700, in the middle of order A-102, and its counters restart at zero.

Run this file, look at the number, then fix report() so it counts every bottle in the order.
Hint: use the whole history, not only the first and last row. Check yourself with:  python3 check.py 3_exercise.py
"""
from line import ORDERS, counters, run


def report(db):
    order, start, end, ordered = ORDERS[1]
    total_0, rejects_0 = counters(db, start)
    total_1, rejects_1 = counters(db, end)
    total = total_1 - total_0
    rejects = rejects_1 - rejects_0
    return order, ordered, total, rejects, total - rejects


if __name__ == "__main__":
    print("filled {2}, rejected {3}, good {4}".format(*report(run(power_loss_at=700))))
