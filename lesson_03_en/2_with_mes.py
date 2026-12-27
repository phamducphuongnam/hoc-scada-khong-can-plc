"""Level 3 sits in between: it knows which order ran when, and what counts as good."""
from line import ORDERS, counters, run


def report(db):
    order, start, end, ordered = ORDERS[1]
    total_0, rejects_0 = counters(db, start)
    total_1, rejects_1 = counters(db, end)
    total = total_1 - total_0
    rejects = rejects_1 - rejects_0
    return order, ordered, total, rejects, total - rejects


if __name__ == "__main__":
    order, ordered, total, rejects, good = report(run())
    print(f"MES: order {order}, filled {total}, rejected {rejects}, good {good}")
    print(f"ERP: order {order}, ordered {ordered}, good {good}, short {ordered - good}" if good < ordered
          else f"ERP: order {order}, ordered {ordered}, good {good}, complete")
