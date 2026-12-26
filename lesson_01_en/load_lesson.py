"""Loads lesson 1 into the FUXA running at 127.0.0.1:1881: Modbus connection to the fake PLC, register table, water tank screen.
WARNING: use it only with a fresh FUXA installed for this lesson."""
import json, urllib.request
I, S = {}, []
TAGS = [  # name, FUXA address (counts from 1), divisor
    ('setpoint', 1, 10),
    ('pump_cmd', 2, 1),
    ('auto_mode', 3, 1),
    ('drain_valve', 4, 1),
    ('level', 5, 10),
    ('pump_running', 6, 1),
    ('alarm_high', 7, 1),
    ('alarm_low', 8, 1),
    ('inflow', 9, 10),
]
def goi(cmd, data):
    r = urllib.request.Request('http://127.0.0.1:1881/api/projectData', json.dumps({'cmd': cmd, 'data': data}).encode(), {'content-type': 'application/json'})
    assert urllib.request.urlopen(r, timeout=10).status == 200
def muc(k, loai, nhan, the, ranges=None, events=None, ten=None, **p):
    I[k] = {'id': k, 'type': loai, 'name': ten or k, 'label': nhan, 'property': dict(variableId='t_'+the if the else None, ranges=ranges or [], events=events or [], actions=[], **p)}
def chu(x, y, t, co=22, mau='#333', dam=400, neo='start'):
    S.append(f'<text id="svg_c{len(S)}" x="{x}" y="{y}" font-family="sans-serif" font-size="{co}" font-weight="{dam}" text-anchor="{neo}" fill="{mau}" stroke-width="0" xml:space="preserve">{t}</text>')
def hop(x, y, w, h, nen='#ffffff', vien='#c3c8cc', r=6):
    S.append(f'<rect id="svg_h{len(S)}" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{nen}" stroke="{vien}" stroke-width="2"/>')
def so(k, x, y, the, dv, co=30, le=1):
    S.append(f'<g id="VAL_{k}" type="svg-ext-value" font-family="sans-serif" font-size="{co}" stroke-width="0" text-anchor="end" fill="#1f2a33"><text id="VAL_{k}t" x="{x}" y="{y}" font-family="sans-serif" font-size="{co}" font-weight="700" text-anchor="end" fill="#1f2a33" stroke-width="0" xml:space="preserve">##.#</text></g>')
    muc('VAL_'+k, 'svg-ext-value', 'Value', the, [{'type': 1, 'min': 0, 'max': 100, 'text': dv.strip(), 'fractionDigits': le}])
def nut(k, x, y, w, t, the, gt, h=52):
    S.append(f'<g id="HXB_{k}" type="svg-ext-html_button" font-family="sans-serif" font-size="20" fill="#fff" stroke="#000" text-anchor="right"><rect id="svg_n{k}" x="{x}" y="{y}" width="{w}" height="{h}" fill="#4a5a68" stroke-width="0"/><foreignObject x="{x}" y="{y}" width="{w}" height="{h}" id="H-HXB_{k}"><BUTTON id="B-HXB_{k}" class="md-btn md-btn-raised" style="width:100%;height:100%;background-color:rgb(74,90,104);color:rgb(255,255,255);font-size:20px;">{t}</BUTTON></foreignObject></g>')
    muc('HXB_'+k, 'svg-ext-html_button', 'HtmlButton', None, ten=t, events=[{'type': 'click', 'action': 'onSetValue', 'actparam': str(gt), 'actoptions': {'variable': {'variableId': 't_'+the}}}])
def den(k, x, y, the, mau, r=14):
    S.append(f'<g id="GSE_{k}" type="svg-ext-gauge_semaphore" font-family="sans-serif" font-size="14" stroke="#7b8790"><ellipse id="GSE_{k}e" cx="{x}" cy="{y}" rx="{r}" ry="{r}" fill="#d5d9dc" stroke="#7b8790"/></g>')
    muc('GSE_'+k, 'svg-ext-gauge_semaphore', 'HtmlSemaphore', the, [{'type': 'range', 'min': 0, 'max': 0, 'color': '#d5d9dc'}, {'type': 'range', 'min': 1, 'max': 1, 'color': mau}])

S.append('<g id="noi_dung" transform="translate(0,100) scale(1.2)">')
chu(48, 62, 'SCADA practice water tank', 34, '#1f2a33', 700); chu(48, 94, 'Data from a fake PLC over Modbus TCP', 18, '#5a6670')
# pipes: pump -> tank -> valve
for x, y, w, h in ((150, 236, 370, 14), (506, 236, 14, 46), (700, 610, 210, 14)): S.append(f'<rect id="svg_o{len(S)}" x="{x}" y="{y}" width="{w}" height="{h}" fill="#9aa5ad" stroke-width="0"/>')
hop(456, 276, 252, 372, '#e7eaec', '#7b8790', 14)
S.append('<g id="GXP_bon" type="svg-ext-gauge_progress" font-family="sans-serif" font-size="14" stroke="null"><rect id="A-GXP_bon" x="472" y="292" width="220" height="340" fill="#f6f7f8" stroke="null"/><rect id="B-GXP_bon" x="472" y="462" width="220" height="170" fill="#7fa8c4" stroke="null"/><foreignObject id="H-GXP_bon" x="472" y="292" width="220" height="340" font-size="14"/></g>')
muc('GXP_bon', 'svg-ext-gauge_progress', 'HtmlProgress', 'level', [{'type': 'minmax', 'min': 0, 'max': 100, 'style': [False, False], 'color': '#7fa8c4'}])
chu(740, 372, 'Level', 20, '#5a6670'); so('muc', 905, 420, 'level', ' %', 44)
# pump
S.append('<g id="MTR_bom" type="svg-ext-proceng-motor" fill="#d5d9dc" stroke="#4a5a68" font-size="14" font-family="sans-serif"><ellipse id="cMTR_bom" cx="150" cy="243" rx="46" ry="46" stroke="#4a5a68" stroke-width="3"/><path id="sMTR_bom" d="M150,199L194,243L150,287L150,199z" fill="#4a5a68" stroke="null"/></g>')
muc('MTR_bom', 'svg-ext-proceng-motor', 'Proc-Eng', 'pump_running', [{'type': 'range', 'min': 0, 'max': 0, 'color': '#d5d9dc'}, {'type': 'range', 'min': 1, 'max': 1, 'color': '#5fae7b'}])
chu(150, 322, 'Feed pump', 20, neo='middle'); so('ll', 350, 216, 'inflow', ' L/min', 24, 0)
# drain valve
S.append('<g id="VLA_xa" type="svg-ext-proceng-valve" fill="#7b8790" stroke="#4a5a68" font-size="14" font-family="sans-serif"><path id="tlVLA_xa" d="M910,590L950,617L910,644L910,590z" stroke="#4a5a68"/><path id="trVLA_xa" d="M990,644L950,617L990,590L990,644z" stroke="#4a5a68"/></g>')
muc('VLA_xa', 'svg-ext-proceng-valve', 'Proc-Eng', 'drain_valve', [{'type': 'range', 'min': 0, 'max': 0, 'color': '#d5d9dc'}, {'type': 'range', 'min': 1, 'max': 100, 'color': '#7fa8c4'}])
chu(950, 682, 'Drain valve', 20, neo='middle'); so('van', 990, 574, 'drain_valve', ' %', 24, 0)
# control panel
hop(1050, 130, 500, 372); chu(1076, 172, 'Control', 24, '#1f2a33', 700)
chu(1076, 226, 'Mode'); nut('auto', 1240, 194, 140, 'Auto', 'auto_mode', 1); nut('tay', 1392, 194, 134, 'Manual', 'auto_mode', 0)
chu(1076, 300, 'Pump'); nut('bat', 1240, 268, 140, 'On', 'pump_cmd', 1); nut('tat', 1392, 268, 134, 'Off', 'pump_cmd', 0)
chu(1076, 374, 'Setpoint'); nut('d40', 1240, 342, 92, '40', 'setpoint', 40); nut('d60', 1337, 342, 92, '60', 'setpoint', 60); nut('d80', 1434, 342, 92, '80', 'setpoint', 80)
chu(1076, 448, 'Drain valve'); nut('v0', 1240, 416, 92, '0', 'drain_valve', 0); nut('v60', 1337, 416, 92, '60', 'drain_valve', 60); nut('v100', 1434, 416, 92, '100', 'drain_valve', 100)
hop(1050, 526, 500, 150); chu(1076, 566, 'Alarms', 24, '#1f2a33', 700)
den('cao', 1092, 604, 'alarm_high', '#d63a2f'); chu(1120, 612, 'High level'); den('thap', 1092, 646, 'alarm_low', '#e0a100'); chu(1120, 654, 'Low level')
chu(1420, 566, 'SP', 20, neo='end'); so('dat', 1526, 566, 'setpoint', ' %', 24, 0)
den('td', 1222, 220, 'auto_mode', '#4a5a68', 8)
W, H = 1900, 1060
goi('set-device', {'id': 'fake_plc', 'name': 'Water tank', 'type': 'ModbusTCP', 'enabled': True, 'polling': 500,
    'property': {'address': '127.0.0.1:5020', 'slaveid': '1', 'port': None, 'slot': None, 'rack': None, 'connectionOption': 'TcpPort'},
    'tags': {'t_'+n: {'id': 't_'+n, 'name': n, 'label': n, 'type': 'UInt16', 'memaddress': '400000', 'address': str(a), 'divisor': c} for n, a, c in TAGS}})
goi('set-view', {'id': 'v_bon', 'name': 'WaterTank', 'type': 'svg', 'profile': {'width': W, 'height': H, 'bkcolor': '#eef0f2ff', 'margin': 0}, 'items': I, 'variables': {}, 'property': {'events': []},
  'svgcontent': f'<svg width="{W}" height="{H}" xmlns="http://www.w3.org/2000/svg" xmlns:svg="http://www.w3.org/2000/svg" xmlns:html="http://www.w3.org/1999/xhtml"><g><title>Layer 1</title>'+''.join(S)+'</g></g></svg>'})
goi('layout', {'start': 'v_bon', 'autoresize': False, 'navigation': {'mode': 'void', 'type': 'block', 'items': []}, 'header': {'title': '', 'alarms': 'hide', 'infos': 'hide', 'bkcolor': '#eef0f2'}, 'showdev': False, 'inputdialog': 'false', 'hidenavigation': True, 'zoom': 'disabled'})
print('loaded', len(I), 'screen items')
