"""Level 4 reads Level 1 directly: 'just give the ERP the PLC counter'."""
from line import ORDERS, counters, run


def report(db):
    order, start, end, ordered = ORDERS[1]
    total, _ = counters(db, end)
    return order, ordered, total


if __name__ == "__main__":
    order, ordered, made = report(run())
    print(f"ERP: order {order}, ordered {ordered}, made {made}")
