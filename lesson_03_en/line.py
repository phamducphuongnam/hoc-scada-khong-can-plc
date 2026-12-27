"""Levels 1 and 2 of a simulated bottling line. One step = one second.

Level 1 (PLC):   two counters. It has no idea what an order is.
Level 2 (SCADA): stores both counters every second, with the time.
"""
import sqlite3

# Level 3 already knows which order ran when. (order, start second, end second, bottles ordered)
ORDERS = [("A-101", 0, 340, 300), ("A-102", 400, 960, 500)]


def run(power_loss_at=None):
    """Run the line for 1000 seconds. Returns the SCADA database (in memory)."""
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE history (t INTEGER PRIMARY KEY, total INTEGER, rejects INTEGER)")
    total = rejects = made = 0
    for t in range(1001):
        if t == power_loss_at:
            total = rejects = 0          # these counters are not retentive: power loss clears them
        running = any(start < t <= end for _, start, end, _ in ORDERS)
        jam = 600 < t <= 630             # half a minute of downtime inside order A-102
        if running and not jam:
            made += 1
            total += 1
            if made % 25 == 0:           # the camera rejects every 25th bottle
                rejects += 1
        db.execute("INSERT INTO history VALUES (?, ?, ?)", (t, total, rejects))
    return db


def counters(db, t):
    return db.execute("SELECT total, rejects FROM history WHERE t = ?", (t,)).fetchone()
