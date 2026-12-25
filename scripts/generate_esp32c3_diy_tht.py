#!/usr/bin/env python3
"""
ESP32-C3 Matter 5-12V 1-Relay — 100% Through-Hole DIY Soldering Edition (Rev 2.2)
Board Size: 48.0 x 32.0 mm (1,536 mm^2) — ZERO SMD PARTS!
Designed specifically for a regular manual soldering iron:
  - U3: ESP32-C3 SuperMini plug-in module (2.54mm THT headers, built-in USB-C, antenna & 3.3V LDO)
  - U1: Mini-360 / MP1584EN 4-pin THT buck module (set to 3.3V -> auto works 4.5-24V!)
        (Or set to 5V for 7-12V input / bridge JP_5V for 5V input with 5V relay)
  - K1: Hongfa HF3FF/003-1ZS (3V coil) or HF3FF/005-1ZS (5V coil, 10A/250VAC SPDT)
        with milled 1.6 x 13.0 mm Edge.Cuts isolation slot between coil & contacts
  - Q1: BC547B / 2N2222A (TO-92 easy 3-leg THT transistor!)
  - D1: 1N5819 (DO-41 THT Schottky reverse polarity)
  - D2: 1N4007 (DO-41 THT flyback diode)
  - R1: 1k 1/4W Axial THT (base resistor on non-strapping IO4)
  - R2: 10k 1/4W Axial THT (default-OFF pull-down)
  - J1: 2-pin 5.08mm (5-12V DC In) | J2: 3-pin 5.08mm (COM/NO/NC) | J3: 1x6 2.54mm Spare GPIOs
"""

import csv
import json
import uuid
import zipfile
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "dc12v_1relay_boards" / "esp32c3_diy_tht_48x32"
GBR_DIR = ROOT / "gerbers"
GBR_DIR.mkdir(parents=True, exist_ok=True)

SLUG = "esp32c3_diy_tht_48x32"
W, H = 52.0, 32.0

SLOTS = [("SLOT_K1_ISO", 21.8, 14.5, 1.6, 13.0)]
HOLES = [(2.6, 2.6, 2.2), (49.4, 29.4, 2.2)]
ANTENNA_KEEPOUT = (35.5, 1.0, 51.0, 9.5)

# 100% Through-Hole non-overlapping placement:
# (ref, val, mpn, fp, x, y, w, h, color, desc, inr_est, pads: [(dx,dy,pw,ph,drill)])
PARTS = [
    ("J1", "5-12V_IN",     "WJ500V-5.08-2P",  "TB_5.08_2P",     5.2,  7.0,  7.4, 10.6, "#0284c7", "5-12V DC Input (+/-)",             15, [(0,-2.54,2.8,2.8,1.3),(0,2.54,2.8,2.8,1.3)]),
    ("J2", "RLY_OUT_3P",   "WJ500V-5.08-3P",  "TB_5.08_3P",     5.2, 21.5,  7.4, 15.6, "#1e6b3a", "SPDT Relay Out (COM/NO/NC)",       20, [(0,-5.08,2.8,2.8,1.3),(0,0,2.8,2.8,1.3),(0,5.08,2.8,2.8,1.3)]),
    ("D1", "1N5819",       "1N5819_DO41",     "DO-41_P7.62",   14.2,  3.8,  8.6,  2.8, "#1a1a1a", "Reverse-Polarity Schottky (THT)",   3, [(-3.81,0,2.0,2.0,1.0),(3.81,0,2.0,2.0,1.0)]),
    ("U1", "MINI360_BUCK", "Mini-360_MP2307", "Module_4P_THT", 17.2,  9.6, 15.0,  7.4, "#20262e", "4.75-23V->3.3V/5V THT Buck Mod",   45, [(-6.0,-2.5,2.0,2.0,1.0),(-6.0,2.5,2.0,2.0,1.0),(6.0,-2.5,2.0,2.0,1.0),(6.0,2.5,2.0,2.0,1.0)]),
    ("K1", "HF3FF_3V/5V",  "HF3FF/003-1ZS",   "Relay_THT_10A", 18.0, 22.0, 16.0, 15.2, "#1a3c6e", "10A 250VAC SPDT Relay (3V coil)",  42, [(-5.5,-5.0,2.5,2.5,1.3),(-5.5,0,2.5,2.5,1.3),(-5.5,5.0,2.5,2.5,1.3),(6.0,-4.5,2.2,2.2,1.1),(6.0,4.5,2.2,2.2,1.1)]),
    ("R1", "1K_0.25W",     "CFR-25JB-52-1K",  "R_Axial_P7.62", 31.2,  4.0,  8.0,  2.4, "#c9a66b", "Base Resistor (IO4 -> Q1)",         1, [(-3.81,0,1.8,1.8,0.9),(3.81,0,1.8,1.8,0.9)]),
    ("R2", "10K_0.25W",    "CFR-25JB-52-10K", "R_Axial_P7.62", 31.2,  7.6,  8.0,  2.4, "#c9a66b", "Default-OFF Pull-Down (IO4->GND)",  1, [(-3.81,0,1.8,1.8,0.9),(3.81,0,1.8,1.8,0.9)]),
    ("Q1", "BC547B",       "BC547B_TO92",     "TO-92_Inline",  31.2, 12.2,  5.6,  3.2, "#1a1a1a", "NPN Relay Driver (Easy TO-92!)",    3, [(-1.8,0,1.6,1.6,0.8),(0,0,1.6,1.6,0.8),(1.8,0,1.6,1.6,0.8)]),
    ("D2", "1N4007",       "1N4007_DO41",     "DO-41_P7.62",  31.2, 17.5,  8.6,  2.8, "#1a1a1a", "Relay Flyback Diode (THT)",         2, [(-3.81,0,2.0,2.0,1.0),(3.81,0,2.0,2.0,1.0)]),
    ("U3", "ESP32-C3_SM",  "ESP32-C3_SuperMini","Hdr_2x8_2.54",43.5, 13.0, 14.0, 21.0, "#3b82f6", "Plug-in Dev Board (USB-C+BLE+WiFi)",240, [(-5.8,-8.89+i*2.54,1.8,1.8,1.0) for i in range(8)] + [(5.8,-8.89+i*2.54,1.8,1.8,1.0) for i in range(8)]),
    ("J3", "GPIO_1x6",     "PinHdr_1x06_2.54","Hdr_1x06_2.54", 39.0, 28.0, 15.6,  2.8, "#ca8a04", "Spare GPIOs: IO0/1/5/6/7/10",       5, [(-6.35+i*2.54,0,1.8,1.8,1.0) for i in range(6)]),
]

TRACES = [
    ("F.Cu", 2.0, [(5.2,16.42),(12.5,17.0)]),
    ("F.Cu", 2.0, [(5.2,21.5),(12.5,22.0)]),
    ("F.Cu", 2.0, [(5.2,26.58),(12.5,27.0)]),
    ("F.Cu", 0.9, [(5.2,4.46),(10.39,4.0)]),
    ("F.Cu", 0.9, [(18.01,4.0),(11.5,7.3)]),
    ("F.Cu", 0.9, [(23.5,7.3),(33.7,4.11)]),
    ("F.Cu", 0.6, [(24.0,17.5),(24.39,16.0)]),
    ("F.Cu", 0.6, [(24.0,26.5),(26.4,11.4)]),
    ("F.Cu", 0.4, [(33.7,11.73),(31.81,4.0)]),
    ("F.Cu", 0.4, [(24.19,4.0),(24.19,7.2),(28.2,11.4)]),
]

def _uid(): return str(uuid.uuid4())
def g(v): return int(round(v * 10000))
def hdr(d): return [f"G04 {SLUG} - {d}*", "%FSLAX44Y44*%", "%MOMM*%", "%LPD*%"]

def write_gbr(name, desc, fn):
    aps, amap, body = [], {}, []
    def ap(k, *dims):
        key = (k, tuple(round(d,3) for d in dims))
        if key not in amap:
            c = 10 + len(aps)
            amap[key] = c
            aps.append(f"%ADD{c}C,{dims[0]:.4f}*%" if k=="C" else f"%ADD{c}R,{dims[0]:.4f}X{dims[1]:.4f}*%")
        return amap[key]
    fn(body, ap)
    (GBR_DIR / name).write_text("\n".join(hdr(desc)+aps+body+["M02*"])+"\n", encoding="utf-8")

def copper(layer):
    def _fn(body, ap):
        if layer == "B.Cu":
            body += ["G36*", f"X{g(24.0)}Y{g(H-2.0)}D02*", f"X{g(46.5)}Y{g(H-2.0)}D01*",
                     f"X{g(46.5)}Y{g(H-30.5)}D01*", f"X{g(24.0)}Y{g(H-30.5)}D01*", f"X{g(24.0)}Y{g(H-2.0)}D01*", "G37*"]
        for tly, tw, pts in TRACES:
            if tly != layer: continue
            body.append(f"D{ap('C', tw)}*")
            for i in range(len(pts)-1):
                body += [f"X{g(pts[i][0])}Y{g(H-pts[i][1])}D02*", f"X{g(pts[i+1][0])}Y{g(H-pts[i+1][1])}D01*"]
        for p in PARTS:
            for dx, dy, pw, ph, dr in p[11]:
                body.append(f"D{ap('R', pw, ph)}*")
                body.append(f"X{g(p[4]+dx)}Y{g(H-(p[5]+dy))}D03*")
    return _fn

def mask(layer):
    def _fn(body, ap):
        for p in PARTS:
            for dx, dy, pw, ph, dr in p[11]:
                body.append(f"D{ap('R', pw+0.12, ph+0.12)}*")
                body.append(f"X{g(p[4]+dx)}Y{g(H-(p[5]+dy))}D03*")
    return _fn

def silk(layer):
    def _fn(body, ap):
        if layer != "F.SilkS": return
        body.append(f"D{ap('C', 0.15)}*")
        for p in PARTS:
            x, y, hw, hh = p[4], p[5], p[6]/2, p[7]/2
            for x1,y1,x2,y2 in [(x-hw,y-hh,x+hw,y-hh),(x+hw,y-hh,x+hw,y+hh),(x+hw,y+hh,x-hw,y+hh),(x-hw,y+hh,x-hw,y-hh)]:
                body += [f"X{g(x1)}Y{g(H-y1)}D02*", f"X{g(x2)}Y{g(H-y2)}D01*"]
    return _fn

def outline(body, ap):
    body.append(f"D{ap('C', 0.15)}*")
    for x1,y1,x2,y2 in [(0,0,W,0),(W,0,W,H),(W,H,0,H),(0,H,0,0)]:
        body += [f"X{g(x1)}Y{g(H-y1)}D02*", f"X{g(x2)}Y{g(H-y2)}D01*"]
    for _, sx, sy, sw, sh in SLOTS:
        for x1,y1,x2,y2 in [(sx,sy,sx+sw,sy),(sx+sw,sy,sx+sw,sy+sh),(sx+sw,sy+sh,sx,sy+sh),(sx,sy+sh,sx,sy)]:
            body += [f"X{g(x1)}Y{g(H-y1)}D02*", f"X{g(x2)}Y{g(H-y2)}D01*"]

def main():
    # Overlap check
    overlaps = []
    for i in range(len(PARTS)):
        for j in range(i+1, len(PARTS)):
            a, b = PARTS[i], PARTS[j]
            if a[4]-a[6]/2 < b[4]+b[6]/2-0.1 and a[4]+a[6]/2 > b[4]-b[6]/2+0.1 and a[5]-a[7]/2 < b[5]+b[7]/2-0.1 and a[5]+a[7]/2 > b[5]-b[7]/2+0.1:
                overlaps.append(f"{a[0]}<->{b[0]}")

    # Write Gerbers + Drill (all drills >= 0.8mm — 100% INDiPCB Offer-tier & LionCircuits friendly!)
    write_gbr(f"{SLUG}-F_Cu.gbr", "Top Copper", copper("F.Cu"))
    write_gbr(f"{SLUG}-B_Cu.gbr", "Bottom Copper", copper("B.Cu"))
    write_gbr(f"{SLUG}-F_Mask.gbr", "Top Mask", mask("F.Mask"))
    write_gbr(f"{SLUG}-B_Mask.gbr", "Bottom Mask", mask("B.Mask"))
    write_gbr(f"{SLUG}-F_Silkscreen.gbr", "Top Silk", silk("F.SilkS"))
    write_gbr(f"{SLUG}-Edge_Cuts.gbr", "Outline + K1 Slot", outline)

    tools, holes_out = {}, []
    for p in PARTS:
        for dx, dy, _, _, dr in p[11]:
            d = round(dr, 2)
            tools.setdefault(d, f"T{len(tools)+1}")
            holes_out.append((tools[d], p[4]+dx, H-(p[5]+dy)))
    for mx, my, dr in HOLES:
        d = round(dr, 2)
        tools.setdefault(d, f"T{len(tools)+1}")
        holes_out.append((tools[d], mx, H-my))
    drl = ["M48", f"; {SLUG} THT Drill (>=0.8mm)", "METRIC,TZ"] + [f"{tc}C{dia:.3f}" for dia, tc in sorted(tools.items(), key=lambda kv:kv[1])] + ["%"]
    for tc in sorted(set(h[0] for h in holes_out)):
        drl.append(tc)
        drl += [f"X{hx:.3f}Y{hy:.3f}" for ht, hx, hy in holes_out if ht == tc]
    drl.append("M30")
    (GBR_DIR / f"{SLUG}.drl").write_text("\n".join(drl)+"\n", encoding="utf-8")

    zip_path = ROOT / f"{SLUG}_gerbers.zip"
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
        for fp in sorted(GBR_DIR.iterdir()):
            zf.write(fp, arcname=fp.name)

    # KiCad 8 file
    pcb = [
        '(kicad_pcb (version 20240108) (generator "esp32c3_diy_tht")',
        '  (general (thickness 1.6))',
        f'  (title_block (title "ESP32-C3 DIY THT 5-12V 1-Relay") (rev "Rev 2.2 (48x32mm)") (date "{datetime.now().strftime("%Y-%m-%d")}"))',
        '  (layers (0 "F.Cu" signal) (31 "B.Cu" signal) (37 "F.SilkS" user) (44 "Edge.Cuts" user))',
        f'  (gr_rect (start 0 0) (end {W} {H}) (stroke (width 0.15) (type solid)) (fill none) (layer "Edge.Cuts") (tstamp {_uid()}))',
    ]
    for _, sx, sy, sw, sh in SLOTS:
        pcb.append(f'  (gr_rect (start {sx} {sy}) (end {sx+sw} {sy+sh}) (stroke (width 0.15) (type solid)) (fill none) (layer "Edge.Cuts") (tstamp {_uid()}))')
    for p in PARTS:
        pcb.append(f'  (footprint "{p[3]}" (layer "F.Cu") (at {p[4]} {p[5]}) (tstamp {_uid()}) (fp_text reference "{p[0]}" (at 0 {-p[7]/2-0.8}) (layer "F.SilkS") (effects (font (size 0.7 0.7) (thickness 0.12)))) (fp_rect (start {-p[6]/2:.2f} {-p[7]/2:.2f}) (end {p[6]/2:.2f} {p[7]/2:.2f}) (stroke (width 0.15) (type solid)) (fill none) (layer "F.SilkS")))')
    pcb.append(')')
    (ROOT / f"{SLUG}.kicad_pcb").write_text("\n".join(pcb), encoding="utf-8")

    # BOM CSV (India market prices in INR!)
    total_inr = sum(p[10] for p in PARTS)
    with (ROOT / f"BOM_{SLUG}.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["Ref", "Value", "MPN / Module", "Footprint", "Description", "Est India Price (INR)"])
        for p in PARTS:
            w.writerow([p[0], p[1], p[2], p[3], p[9], f"₹{p[10]}"])

    # 2D SVG
    S, PAD = 14.0, 36
    SW, SH = int(W*S + PAD*2), int(H*S + PAD*2 + 38)
    def px(x): return PAD + x*S
    def py(y): return PAD + 28 + y*S
    s = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {SW} {SH}" width="{SW}" height="{SH}" style="background:#0b1220;font-family:Consolas,Segoe UI,monospace">',
        f'<text x="{PAD}" y="22" fill="#f8fafc" font-size="14" font-weight="bold">ESP32-C3 DIY Through-Hole 5–12V 1-Relay ({W}×{H} mm — ZERO SMD!)</text>',
        f'<rect x="{px(0)}" y="{py(0)}" width="{W*S}" height="{H*S}" rx="8" fill="#0d4f2f" stroke="#22c55e" stroke-width="2.2"/>',
        f'<rect x="{px(ANTENNA_KEEPOUT[0])}" y="{py(ANTENNA_KEEPOUT[1])}" width="{(ANTENNA_KEEPOUT[2]-ANTENNA_KEEPOUT[0])*S}" height="{(ANTENNA_KEEPOUT[3]-ANTENNA_KEEPOUT[1])*S}" fill="#0f172a" fill-opacity="0.72" stroke="#38bdf8" stroke-dasharray="4,3"/>',
        f'<text x="{px(39.0)}" y="{py(5.0)}" fill="#7dd3fc" font-size="8" font-weight="bold" text-anchor="middle">RF KEEP-OUT</text>',
    ]
    for tly, tw, pts in TRACES:
        d = " ".join(f"{'M' if i==0 else 'L'} {px(x):.1f} {py(y):.1f}" for i,(x,y) in enumerate(pts))
        s.append(f'<path d="{d}" fill="none" stroke="#ef4444" stroke-width="{max(2,tw*S*0.7):.1f}" stroke-linecap="round"/>')
    for _, sx, sy, sw, sh in SLOTS:
        s.append(f'<rect x="{px(sx)}" y="{py(sy)}" width="{sw*S}" height="{sh*S}" rx="3" fill="#0b1220" stroke="#facc15" stroke-width="2"/>')
    for mx, my, md in HOLES:
        s.append(f'<circle cx="{px(mx)}" cy="{py(my)}" r="{(md+2)*S/2}" fill="#ca8a04" fill-opacity="0.7" stroke="#fde047"/>')
        s.append(f'<circle cx="{px(mx)}" cy="{py(my)}" r="{md*S/2}" fill="#0b1220"/>')
    for p in PARTS:
        s.append(f'<rect x="{px(p[4]-p[6]/2):.1f}" y="{py(p[5]-p[7]/2):.1f}" width="{p[6]*S:.1f}" height="{p[7]*S:.1f}" rx="3" fill="{p[8]}" fill-opacity="0.88" stroke="#f8fafc" stroke-width="1"/>')
        for dx, dy, pw, ph, dr in p[11]:
            s.append(f'<circle cx="{px(p[4]+dx):.1f}" cy="{py(p[5]+dy):.1f}" r="{max(2.5,dr*S/2+1.5):.1f}" fill="#eab308"/>')
            s.append(f'<circle cx="{px(p[4]+dx):.1f}" cy="{py(p[5]+dy):.1f}" r="{max(1.5,dr*S/2):.1f}" fill="#0b1220"/>')
        s.append(f'<text x="{px(p[4]):.1f}" y="{py(p[5])+3:.1f}" fill="#f8fafc" font-size="{9 if p[6]*S>40 else 7.5}" font-weight="bold" text-anchor="middle">{p[0]}</text>')
    s.append('</svg>')
    (ROOT / f"{SLUG}_layout.svg").write_text("\n".join(s), encoding="utf-8")

    print(f"DIY THT Rev 2.2 (48x32mm) generated under: {ROOT}")
    print(f"Est. India DIY parts/board: ~INR {total_inr} | 5 pcs w/ LionCircuits bare PCB (INR 944 incl GST): ~INR {944 + total_inr*5} total (~INR {round((944 + total_inr*5)/5)}/pc!)")
    print(f"Overlaps: {overlaps if overlaps else 'NONE (0 overlaps!)'}")
    print(f"Gerber ZIP: {zip_path} ({zip_path.stat().st_size} bytes)")

if __name__ == "__main__":
    main()
