"""Grades the lesson 1 exercise:  python3 check_solution.py [your file, default fake_plc.py]"""
import importlib.util, sys
f = sys.argv[1] if len(sys.argv) > 1 else 'fake_plc.py'
s = importlib.util.spec_from_file_location('plc', f); p = importlib.util.module_from_spec(s); s.loader.exec_module(p)
def run(minutes): return [(p.step(0.1), p.R[4])[1] for _ in range(int(minutes*600))]
def grade(name, ok, detail): print('PASS' if ok else 'FAIL', '-', name, '-', detail); return ok
p.R[:4] = [600, 0, 1, 60]
low, high = min(x := run(20)[6000:]), max(x)
ok = [grade('auto still holds the setpoint', 530 <= low and high <= 670, f'{low/10}..{high/10} %')]
p.R[:4] = [600, 1, 0, 0]
top = max(run(20))
ok.append(grade('manual pump stops by itself near 95 %', 930 <= top <= 960, f'highest level {top/10} %'))
p.step.level = 0.5; p.R[:4] = [600, 1, 0, 0]; p.step(0.1)
ok.append(grade('manual pump still runs below the limit', p.R[5] == 1, f'pump running = {p.R[5]}'))
sys.exit(0 if all(ok) else 1)
