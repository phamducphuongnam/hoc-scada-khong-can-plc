"""Add up the change from each second to the next. If a counter went down, it restarted from zero."""
from line import ORDERS, run


def grown(values):
    return sum(b - a if b >= a else b for a, b in zip(values, values[1:]))


def report(db):
    order, start, end, ordered = ORDERS[1]
    rows = db.execute("SELECT total, rejects FROM history WHERE t BETWEEN ? AND ? ORDER BY t", (start, end)).fetchall()
    total, rejects = grown([r[0] for r in rows]), grown([r[1] for r in rows])
    return order, ordered, total, rejects, total - rejects


if __name__ == "__main__":
    print("filled {2}, rejected {3}, good {4}".format(*report(run(power_loss_at=700))))
