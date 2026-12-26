# Lesson 1: Build a SCADA screen for a water tank, no PLC needed

You need Python 3.8 or newer and Node.js. Tested on macOS with Node 24. Not tested on Windows yet.

## Steps
1. Open an empty folder and copy the four `.py` files into it.
2. Install FUXA (open-source SCADA, MIT licence) and the Modbus library:
   ```
   mkdir data
   npm init -y
   npm install @frangoteam/fuxa@1.3.6 modbus-serial@8.0.19
   npm rebuild sqlite3 --foreground-scripts
   ```
3. Terminal 1, start the fake PLC: `python3 fake_plc.py`
4. Terminal 2, start FUXA: `node node_modules/@frangoteam/fuxa/main.js --userDir ./data`
5. Terminal 3, load the lesson: `python3 load_lesson.py`
6. Open http://127.0.0.1:1881/home . To see how the screen is drawn, open http://127.0.0.1:1881/editor

## Register table (Modbus TCP, 127.0.0.1 port 5020)
FUXA counts addresses from 1, the Python code counts from 0. Being off by one is the first thing to check.

| FUXA | Python | Meaning | Unit | Writable |
|---|---|---|---|---|
| 1 | 0 | Setpoint | 0.1 % (60 % = 600) | Yes |
| 2 | 1 | Pump command in manual | 0/1 | Yes |
| 3 | 2 | Auto mode | 0/1 | Yes |
| 4 | 3 | Drain valve opening | % | Yes |
| 5 | 4 | Level | 0.1 % | No |
| 6 | 5 | Pump running | 0/1 | No |
| 7 | 6 | High alarm (90 % and above) | 0/1 | No |
| 8 | 7 | Low alarm (10 % and below) | 0/1 | No |
| 9 | 8 | Inflow | 0.1 L/min | No |

## Lock FUXA to your own computer
By default FUXA is open to your whole network and asks for no password. After the first run, open `data/_appdata/settings.js`,
remove the two slashes in front of `uiHost: "127.0.0.1"`, then restart FUXA.

## Exercise
Edit `step()` in `fake_plc.py` so the pump stops by itself at 95 %, even in manual mode.
Grade your work: `python3 check_solution.py`. One possible answer is in `solution.py`.
A real plant also has a separate level switch that does not depend on the PLC. This is a training model, not safety software.
