"""Fake PLC: a water tank with a feed pump and a drain valve that speaks Modbus TCP like a real device. Python standard library only.
  python3 fake_plc.py [port, default 5020]      python3 fake_plc.py --self-test

Holding registers (functions 3/6/16):  0 setpoint (0.1 %)   1 pump command in manual (0/1)   2 auto mode (0/1)   3 drain valve opening (%)
                                       4 measured level (0.1 %)   5 pump running   6 high alarm   7 low alarm   8 inflow (0.1 L/min)
Tank 200 L, pump 40 L/min, drain up to 25 L/min. Auto: pump starts 5 % below the setpoint and stops 5 % above it."""
import socketserver, struct, sys, threading, time
TANK_L, PUMP_LPM, DRAIN_LPM, DEADBAND = 200.0, 40.0, 25.0, 50
R = [600, 0, 1, 60, 300, 0, 0, 0, 0]
WRITABLE, LOCK = {0, 1, 2, 3}, threading.Lock()

def step(dt):
    with LOCK:
        level, setpoint, auto = step.level, R[0], R[2]
        if auto:
            if level*1000 < setpoint-DEADBAND: R[5] = 1
            elif level*1000 > setpoint+DEADBAND: R[5] = 0
        else: R[5] = 1 if R[1] else 0
        if level >= 0.95: R[5] = 0          # safety interlock: stop the pump at 95 %, even in manual
        inflow = PUMP_LPM if R[5] else 0.0
        outflow = DRAIN_LPM*min(R[3], 100)/100*(max(level, 0)**0.5)
        step.level = min(1.0, max(0.0, level+(inflow-outflow)/TANK_L*dt/60))
        R[4], R[8] = round(step.level*1000), round(inflow*10)
        R[6], R[7] = int(R[4] >= 900), int(R[4] <= 100)
step.level = 0.30

def reply(pdu):
    f = pdu[0]
    if f in (3, 4) and len(pdu) == 5:
        a, n = struct.unpack('>HH', pdu[1:])
        if not 1 <= n <= 125: return bytes([f | 128, 3])
        if a+n > len(R): return bytes([f | 128, 2])
        with LOCK: return struct.pack(f'>BB{n}H', f, 2*n, *R[a:a+n])
    if f == 6 and len(pdu) == 5:
        a, v = struct.unpack('>HH', pdu[1:]); values = [v]
    elif f == 16 and len(pdu) >= 6:
        a, n, b = struct.unpack('>HHB', pdu[1:6])
        if b != 2*n or len(pdu) != 6+b: return bytes([f | 128, 3])
        values = struct.unpack(f'>{n}H', pdu[6:])
    else: return bytes([f | 128, 1])
    if any(a+i not in WRITABLE for i in range(len(values))): return bytes([f | 128, 2])
    limits = {0: 1000, 1: 1, 2: 1, 3: 100}
    if any(v > limits[a+i] for i, v in enumerate(values)): return bytes([f | 128, 3])
    with LOCK: R[a:a+len(values)] = values
    return pdu[:5]

class Handler(socketserver.BaseRequestHandler):
    def read(self, n):
        b = b''
        while len(b) < n:
            m = self.request.recv(n-len(b))
            if not m: raise ConnectionError
            b += m
        return b
    def handle(self):
        try:
            while True:
                tid, pid, length, uid = struct.unpack('>HHHB', self.read(7))
                if pid or not 2 <= length <= 254: return
                p = reply(self.read(length-1))
                self.request.sendall(struct.pack('>HHHB', tid, 0, len(p)+1, uid)+p)
        except (ConnectionError, OSError): pass

class Server(socketserver.ThreadingTCPServer):
    allow_reuse_address = daemon_threads = True

def self_test():
    assert reply(struct.pack('>BHH', 3, 0, 9))[1] == 18
    assert reply(struct.pack('>BHH', 6, 4, 1)) == bytes([134, 2])      # measured level is read-only
    assert reply(struct.pack('>BHH', 6, 3, 101)) == bytes([134, 3])
    for _ in range(12000): step(0.1)                                      # 20 min, auto holds about 60 %
    assert 540 <= R[4] <= 660, R
    reply(struct.pack('>BHH', 6, 2, 0)); reply(struct.pack('>BHH', 6, 1, 1))
    for _ in range(12000): step(0.1)
    assert R[4] >= 900 and R[6] == 1, R                                   # manual, pump forgotten: high alarm
    reply(struct.pack('>BHH', 6, 1, 0)); reply(struct.pack('>BHH', 6, 3, 100))
    for _ in range(12000): step(0.1)
    assert R[4] <= 100 and R[7] == 1 and R[6] == 0, R                     # pump off, drain open: low alarm
    print('SELF TEST PASSED', R)

if __name__ == '__main__':
    if '--self-test' in sys.argv: self_test(); sys.exit()
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 5020
    def run():
        while True: step(0.1*SPEEDUP); time.sleep(0.1)
    SPEEDUP = 6                                                             # runs 6x faster than real time
    threading.Thread(target=run, daemon=True).start()
    print(f'Fake PLC listening on 127.0.0.1:{port}', flush=True)
    with Server(('127.0.0.1', port), Handler) as s: s.serve_forever()
