#!/usr/bin/env python3
"""
Dual Ultra-Compact 12V DC Input, 1x 5V Relay PCB Designs:
  - Board A: ESP-01 (ESP8266)       — 42.0 x 28.0 mm (1,176 mm^2)
  - Board B: ESP32-C3-MINI-1-N4     — 42.0 x 32.0 mm (1,344 mm^2)

Both include:
  - 12V DC input + reverse-polarity SS14 + 1A PTC
  - XL1509-5.0E1 buck (12V -> 5V, cool & efficient) + AMS1117-3.3 (5V -> 3.3V)
  - 1x Hongfa HF3FF/005-1ZS 5V Relay (10A 250VAC SPDT) with flyback & default-OFF
  - Spare GPIO breakout header (keep-out for other GPIOs!)
  - Clear RF antenna keep-out zone
  - Complete cost & capability comparison (INR & USD)
"""

import csv
import json
import uuid
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "dc12v_1relay_boards"
ROOT.mkdir(parents=True, exist_ok=True)

def _uid(): return str(uuid.uuid4())
def _gbr(v): return int(round(v * 10000))

BOARDS = {
    "esp01_12v_1r": {
        "title": "ESP-01 (ESP8266) 12V Input 1-Relay Mini",
        "w": 42.0, "h": 28.0,
        "keepout": (29.0, 1.0, 41.5, 11.0),
        "holes": [(2.5, 2.5, 2.2), (39.5, 25.5, 2.2)],
        "components": [
            # ref, val, mpn, fp, x, y, w, h, color, desc, usd_5pc, usd_100pc, usd_1k
            ("J1",  "12V_IN_2P",     "WJ500V-5.08-2P",  "TB_5.08_2P",     5.5,  7.0,  7.5, 10.5, "#1e6b3a", "12V DC Input (+/-)",            0.25, 0.16, 0.12),
            ("J2",  "RLY_OUT_3P",    "WJ500V-5.08-3P",  "TB_5.08_3P",     5.5, 20.0,  7.5, 15.2, "#1e6b3a", "SPDT Relay Out (COM/NO/NC)",    0.32, 0.22, 0.17),
            ("K1",  "HF3FF/005-1ZS", "HF3FF/005-1ZS",   "Relay_5V_10A",  19.0, 19.5, 19.0, 15.0, "#1a3c6e", "5V Coil, 10A 250VAC SPDT",      0.75, 0.50, 0.38),
            ("U1",  "XL1509-5.0E1",  "XL1509-5.0E1",    "SOIC-8",        14.0,  6.5,  5.0,  4.0, "#1a1a1a", "12V->5V 2A Buck Converter",     0.45, 0.26, 0.18),
            ("L1",  "47uH_2A",       "CD54-470MC",      "IND_5x5",       20.0,  6.5,  5.4,  5.4, "#334155", "Buck Inductor 47uH",            0.18, 0.09, 0.06),
            ("U2",  "AMS1117-3.3",   "AMS1117-3.3",     "SOT-223",       25.8,  6.5,  6.2,  3.5, "#1a1a1a", "5V->3.3V 800mA LDO",            0.12, 0.07, 0.05),
            ("U3",  "ESP-01S",       "ESP-01S (4MB)",   "Header_2x4",    35.5, 10.5, 14.3, 18.0, "#2563eb", "ESP8266 Wi-Fi Module (No BLE)", 1.65, 1.25, 0.98),
            ("Q1",  "2N7002+D2",     "2N7002/1N4148WS", "SOT-23+SOD323", 31.0, 21.0,  4.5,  2.5, "#1a1a1a", "Relay Driver + Flyback",        0.08, 0.04, 0.03),
            ("PASS","R/C/D1/F1",     "Basic_0603_Kit",  "SMD_Kit",       26.0, 25.0,  6.0,  2.6, "#1c1c1c", "SS14+PTC+Caps+PullUps (IO2 inv)",0.35, 0.18, 0.12),
            ("J3",  "GPIO_HDR_5P",   "PinHdr_1x05",     "Hdr_2.54_5P",   35.5, 25.0, 12.7,  2.5, "#0284c7", "3V3/GND/IO0/TX/RX Breakout",    0.08, 0.04, 0.03),
        ],
        "notes": [
            "NO Bluetooth LE, NO Matter support (ESP8266 lacks BLE & Matter SDK support).",
            "Relay driven via active-LOW inverted stage on GPIO2 (10k pull-up keeps boot safe).",
            "Only 2–3 usable spare GPIOs (IO0, TX/IO1, RX/IO3).",
        ],
    },
    "esp32c3_12v_1r": {
        "title": "ESP32-C3-MINI-1 12V Input 1-Relay Mini (Matter Ready)",
        "w": 42.0, "h": 32.0,
        "keepout": (28.5, 1.0, 41.5, 11.5),
        "holes": [(2.5, 2.5, 2.2), (39.5, 29.5, 2.2)],
        "components": [
            ("J1",  "12V_IN_2P",     "WJ500V-5.08-2P",     "TB_5.08_2P",   5.5,  7.5,  7.5, 10.5, "#1e6b3a", "12V DC Input (+/-)",                0.25, 0.16, 0.12),
            ("J2",  "RLY_OUT_3P",    "WJ500V-5.08-3P",     "TB_5.08_3P",   5.5, 22.0,  7.5, 15.2, "#1e6b3a", "SPDT Relay Out (COM/NO/NC)",        0.32, 0.22, 0.17),
            ("K1",  "HF3FF/005-1ZS", "HF3FF/005-1ZS",      "Relay_5V_10A",19.0, 21.5, 19.0, 15.0, "#1a3c6e", "5V Coil, 10A 250VAC SPDT",          0.75, 0.50, 0.38),
            ("U1",  "XL1509-5.0E1",  "XL1509-5.0E1",       "SOIC-8",      14.0,  6.8,  5.0,  4.0, "#1a1a1a", "12V->5V 2A Buck Converter",         0.45, 0.26, 0.18),
            ("L1",  "47uH_2A",       "CD54-470MC",         "IND_5x5",     20.0,  6.8,  5.4,  5.4, "#334155", "Buck Inductor 47uH",                0.18, 0.09, 0.06),
            ("U2",  "AMS1117-3.3",   "AMS1117-3.3",        "SOT-223",     25.6,  6.8,  6.2,  3.5, "#1a1a1a", "5V->3.3V 800mA LDO",                0.12, 0.07, 0.05),
            ("U3",  "ESP32-C3-MINI-1","ESP32-C3-MINI-1-N4","MINI-1_SMD",  34.8, 12.0, 13.2, 16.6, "#94a3b8", "Wi-Fi 4 + BLE 5.0 Matter (4MB)",    2.10, 1.65, 1.45),
            ("Q1",  "2N7002+D2",     "2N7002/1N4148WS",    "SOT-23+SOD323",31.0, 23.0, 4.5,  2.5, "#1a1a1a", "Relay Driver (IO4) + Flyback",      0.08, 0.04, 0.03),
            ("PASS","R/C/D1/F1",     "Basic_0603_Kit",     "SMD_Kit",     25.5, 29.0,  6.0,  2.6, "#1c1c1c", "SS14+PTC+10k PD+Decoupling",        0.35, 0.18, 0.12),
            ("J3",  "GPIO_HDR_1x8",  "PinHdr_1x08",        "Hdr_2.54_8P", 32.5, 29.0, 20.3,  2.6, "#0284c7", "3V3/GND/IO0/1/5/6/7/10/TX/RX",      0.10, 0.05, 0.04),
        ],
        "notes": [
            "FULL Matter over Wi-Fi + Bluetooth LE 5.0 commissioning support.",
            "Clean non-strapping IO4 relay drive with 10k pull-down (default OFF guaranteed).",
            "8+ spare GPIOs broken out cleanly on J3 (including ADC, I2C, PWM, UART).",
        ],
    },
}

def emit_board(slug, b):
    bd = ROOT / slug
    bd.mkdir(parents=True, exist_ok=True)
    w, h = b["w"], b["h"]

    # BOM CSV
    with (bd / f"BOM_{slug}.csv").open("w", newline="", encoding="utf-8") as f:
        wr = csv.writer(f)
        wr.writerow(["Ref", "Value", "MPN", "Footprint", "Description", "Est 5pc USD", "Est 100pc USD", "Est 1k USD"])
        for c in b["components"]:
            wr.writerow([c[0], c[1], c[2], c[3], c[9], f"${c[10]:.2f}", f"${c[11]:.2f}", f"${c[12]:.2f}"])

    # KiCad 8 outline
    pcb = [
        '(kicad_pcb (version 20240108) (generator "dc12v_1relay_gen")',
        '  (general (thickness 1.6))',
        f'  (title_block (title "{b["title"]}") (date "{datetime.now().strftime("%Y-%m-%d")}"))',
        '  (layers (0 "F.Cu" signal) (31 "B.Cu" signal) (37 "F.SilkS" user) (44 "Edge.Cuts" user))',
        f'  (gr_rect (start 0 0) (end {w} {h}) (stroke (width 0.15) (type solid)) (fill none) (layer "Edge.Cuts") (tstamp {_uid()}))',
    ]
    for mx, my, md in b["holes"]:
        pcb.append(f'  (footprint "M2" (layer "F.Cu") (at {mx} {my}) (tstamp {_uid()}) (pad "" np_thru_hole circle (at 0 0) (size {md+2} {md+2}) (drill {md}) (layers "*.Cu" "*.Mask")))')
    for c in b["components"]:
        pcb.append(f'  (footprint "{c[3]}" (layer "F.Cu") (at {c[4]} {c[5]}) (tstamp {_uid()}) (fp_text reference "{c[0]}" (at 0 {-c[7]/2-1}) (layer "F.SilkS") (effects (font (size 0.7 0.7) (thickness 0.12)))) (fp_rect (start {-c[6]/2:.2f} {-c[7]/2:.2f}) (end {c[6]/2:.2f} {c[7]/2:.2f}) (stroke (width 0.15) (type solid)) (fill none) (layer "F.SilkS")))')
    pcb.append(')')
    (bd / f"{slug}.kicad_pcb").write_text("\n".join(pcb), encoding="utf-8")

    # Edge_Cuts Gerber + Drill
    ec = ["G04 Edge Cuts*", "%FSLAX44Y44*%", "%MOMM*%", "%LPD*%", "%ADD10C,0.1500*%", "D10*"]
    for x1, y1, x2, y2 in [(0,0,w,0),(w,0,w,h),(w,h,0,h),(0,h,0,0)]:
        ec += [f"X{_gbr(x1)}Y{_gbr(h-y1)}D02*", f"X{_gbr(x2)}Y{_gbr(h-y2)}D01*"]
    ec.append("M02*")
    (bd / f"{slug}-Edge_Cuts.gbr").write_text("\n".join(ec)+"\n", encoding="utf-8")
    drl = ["M48", "METRIC,TZ", "T1C2.200", "%", "T1"] + [f"X{mx:.3f}Y{h-my:.3f}" for mx, my, _ in b["holes"]] + ["M30"]
    (bd / f"{slug}.drl").write_text("\n".join(drl)+"\n", encoding="utf-8")

    # 2D SVG
    S, PAD = 14.0, 32
    W, H = int(w*S + PAD*2), int(h*S + PAD*2 + 34)
    def px(x): return PAD + x*S
    def py(y): return PAD + 26 + y*S
    s = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" style="background:#0b1220;font-family:Consolas,Segoe UI,monospace">',
        f'<text x="{PAD}" y="22" fill="#f8fafc" font-size="14" font-weight="bold">{b["title"]} ({w}×{h} mm)</text>',
        f'<rect x="{px(0)}" y="{py(0)}" width="{w*S}" height="{h*S}" rx="8" fill="#0d4f2f" stroke="#22c55e" stroke-width="2.2"/>',
        f'<rect x="{px(b["keepout"][0])}" y="{py(b["keepout"][1])}" width="{(b["keepout"][2]-b["keepout"][0])*S}" height="{(b["keepout"][3]-b["keepout"][1])*S}" fill="#0f172a" fill-opacity="0.72" stroke="#38bdf8" stroke-dasharray="4,3"/>',
        f'<text x="{px((b["keepout"][0]+b["keepout"][2])/2)}" y="{py(5.5)}" fill="#7dd3fc" font-size="8" font-weight="bold" text-anchor="middle">RF KEEP-OUT</text>',
    ]
    for mx, my, md in b["holes"]:
        s.append(f'<circle cx="{px(mx)}" cy="{py(my)}" r="{(md+2)*S/2}" fill="#ca8a04" fill-opacity="0.7" stroke="#fde047"/>')
        s.append(f'<circle cx="{px(mx)}" cy="{py(my)}" r="{md*S/2}" fill="#0b1220"/>')
    for c in b["components"]:
        s.append(f'<rect x="{px(c[4]-c[6]/2):.1f}" y="{py(c[5]-c[7]/2):.1f}" width="{c[6]*S:.1f}" height="{c[7]*S:.1f}" rx="2" fill="{c[8]}" fill-opacity="0.9" stroke="#f8fafc" stroke-width="1"/>')
        s.append(f'<text x="{px(c[4]):.1f}" y="{py(c[5])+3:.1f}" fill="#f8fafc" font-size="{9 if c[6]*S>36 else 7.5}" font-weight="bold" text-anchor="middle">{c[0]}</text>')
    s.append('</svg>')
    (bd / f"{slug}_layout.svg").write_text("\n".join(s), encoding="utf-8")

    return tuple(round(sum(c[i] for c in b["components"]), 2) for i in (10, 11, 12))

def main():
    t_a = emit_board("esp01_12v_1r", BOARDS["esp01_12v_1r"])
    t_b = emit_board("esp32c3_12v_1r", BOARDS["esp32c3_12v_1r"])

    # Bare PCB estimate (5 pc promo tier in India: ~INR 700-950 total for tiny 42x30mm boards!)
    rep = [
        "# 12V DC Input, 1× 5V Relay Mini Boards — ESP-01 vs ESP32-C3 Comparison",
        f"\n**Generated:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
        "\n## Size & Cost Comparison",
        "| Metric | **ESP-01 (`ESP8266`)** | **ESP32-C3-MINI-1 (`Matter`)** | **Difference** |",
        "| :--- | :---: | :---: | :---: |",
        f"| **Board Size** | `42 × 28 mm` (`1,176 mm²`) | `42 × 32 mm` (`1,344 mm²`) | `+4 mm` height (`+14%` area) |",
        f"| **BOM (5 pcs)** | `${t_a[0]:.2f}` (~₹{round(t_a[0]*85)}) | `${t_b[0]:.2f}` (~₹{round(t_b[0]*85)}) | `+${t_b[0]-t_a[0]:.2f}` (+₹{round((t_b[0]-t_a[0])*85)}) |",
        f"| **BOM (100 pcs)** | `${t_a[1]:.2f}` (~₹{round(t_a[1]*85)}) | `${t_b[1]:.2f}` (~₹{round(t_b[1]*85)}) | `+${t_b[1]-t_a[1]:.2f}` (+₹{round((t_b[1]-t_a[1])*85)}) |",
        f"| **BOM (1,000+ pcs)** | `${t_a[2]:.2f}` (~₹{round(t_a[2]*85)}) | `${t_b[2]:.2f}` (~₹{round(t_b[2]*85)}) | `+${t_b[2]-t_a[2]:.2f}` (+₹{round((t_b[2]-t_a[2])*85)}) |",
        "| **Bare PCB (`1k+`, panelized)** | ~₹12–₹18 / pc | ~₹14–₹20 / pc | +₹2 / pc |",
        "| **Total Assembled (`1k+`)** | **~₹220–₹260 / pc** | **~₹265–₹310 / pc** | **~+₹45–₹50 / pc** |",
        "| **Wi-Fi / BLE / Matter** | Wi-Fi only (NO BLE, **NO Matter**) | **Wi-Fi 4 + BLE 5.0 + Matter** | Huge feature win |",
        "| **Spare GPIOs Broken Out** | 3 pins (`IO0, TX, RX`) | **8+ pins (`IO0/1/5/6/7/10/TX/RX`)** | Much easier expansion |",
        "| **Relay Boot Safety** | Active-LOW on `IO2` (strapping pin!) | **Non-strapping `IO4` + `10k` PD** | Cleaner & safer |",
    ]
    (ROOT / "COST_COMPARISON.md").write_text("\n".join(rep)+"\n", encoding="utf-8")
    print(f"ESP-01 BOM: 5pc=${t_a[0]}, 100pc=${t_a[1]}, 1k=${t_a[2]}")
    print(f"ESP32-C3 BOM: 5pc=${t_b[0]}, 100pc=${t_b[1]}, 1k=${t_b[2]}")
    print(f"Diff (1k): +${t_b[2]-t_a[2]:.2f} (~INR {round((t_b[2]-t_a[2])*85)})")

if __name__ == "__main__":
    main()
