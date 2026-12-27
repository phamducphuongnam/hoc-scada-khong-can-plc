# Lesson 3: The ERP said 870 bottles, 509 were good (ISA-95)

You only need Python 3. No packages, no PLC.

```
python3 1_shortcut.py             # the ERP reads the PLC counter directly: 870
python3 2_with_mes.py             # level 3 sits in between: 509 good
python3 3_exercise.py             # power loss mid-order: -79. This is your job
python3 check.py 3_exercise.py    # run this until every line says PASS
```

Exercise: fix `report()` in `3_exercise.py` so it counts every bottle even when the PLC counters restart at zero. My solution: `4_solution.py`.

Simplified for learning: many real PLCs keep their counters through a power loss, a historian often stores the time series, and MES and ERP exchange much more than one number. The order times and quantities are made up. Tested on macOS (27 Dec 2026), not yet on Windows or Linux.
