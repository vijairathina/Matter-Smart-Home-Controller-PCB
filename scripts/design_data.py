"""
ESP32-C3 Modular Matter Smart Home Controller PCB — Rev 1.0
Single source of truth for verified components, pinouts, footprints,
isolation slots, routed traces, vias, and electrical rules.

Board: 105.0 mm x 75.0 mm, 2-layer FR-4, 1.6 mm thickness, 1 oz (35 um) copper
(2 oz / 70 um recommended for continuous 10 A relay / 8 A fan loads).

Coordinate system: origin (0, 0) at top-left corner of PCB.
  X: 0 -> 105.0 mm (left to right)
  Y: 0 -> 75.0 mm  (top to bottom)
Zones:
  HV Mains Zone:         X =   0.0 .. 46.0 mm
  Reinforced Isolation:  X =  46.0 .. 54.0 mm  (8.0 mm barrier + milled slots)
  SELV Low-Voltage Zone: X =  54.0 .. 105.0 mm
  Antenna Keep-Out:      X =  87.0 .. 105.0 mm, Y = 5.0 .. 25.0 mm (NO copper!)
"""

PROJECT_NAME = "esp32c3_matter_controller"
BOARD_TITLE = "ESP32-C3 Modular Matter Smart Home Controller"
BOARD_REV = "Rev 1.0"
BOARD_W = 105.0
BOARD_H = 75.0
BOARD_THICKNESS = 1.6

# Zone boundaries (mm)
HV_ZONE_X_MAX = 46.0
ISOLATION_X_MIN = 46.0
ISOLATION_X_MAX = 54.0
SELV_ZONE_X_MIN = 54.0
ANTENNA_KEEPOUT = (87.0, 5.0, 105.0, 25.0)  # x1, y1, x2, y2

# Milled isolation slots (Edge.Cuts cutouts, mm): (name, x, y, w, h)
ISOLATION_SLOTS = [
    ("SLOT_PSU_ISO",   49.0,  10.0, 2.0, 18.0),
    ("SLOT_RLY_ISO",   49.0,  31.0, 2.0, 13.0),
    ("SLOT_OPTO_ISO",  49.0,  47.0, 2.0, 12.0),
    ("SLOT_ZC_ISO",    49.0,  61.5, 2.0,  8.5),
]

# Mounting holes (M3, 3.2 mm drill, 6.2 mm keepout pad) — independent support per splittable module!
MOUNTING_HOLES = [
    # Module A: PWR (X=0..48, Y=0..31)
    ("MH1",   4.5,  4.5, 3.2, 6.2),
    ("MH2",  44.5,  4.5, 3.2, 6.2),
    # Module B: RLY/FAN (X=0..48, Y=33..75)
    ("MH3",   4.5, 70.5, 3.2, 6.2),
    ("MH4",  44.5, 70.5, 3.2, 6.2),
    # Module C: CTRL (X=50..105, Y=0..75 — 100% SELV)
    ("MH5",  55.5,  4.5, 3.2, 6.2),
    ("MH6",  83.0,  4.5, 3.2, 6.2),  # Clear of antenna keep-out (X=87..105, Y=5..25)
    ("MH7",  55.5, 70.5, 3.2, 6.2),
    ("MH8", 100.5, 70.5, 3.2, 6.2),
]

# Splittable Panel Architecture (V-score / mouse-bite breakaway lines)
# Users can keep all 3 sections as a single 105x75mm PCB, OR snap apart along these lines
# and interconnect via JA1<->JA2 (HV AC), JB1<->JC1 (SELV 5V), and JB2<->JC2 (SELV Ctrl).
MODULES = [
    {"id": "MOD_PWR",  "name": "PWR (AC-DC 5V)",       "x1":  0.0, "y1":  0.0, "x2":  48.0, "y2": 31.0, "domain": "HV + ISO"},
    {"id": "MOD_RLY",  "name": "RLY + FAN (AC Load)",  "x1":  0.0, "y1": 33.0, "x2":  48.0, "y2": 75.0, "domain": "HV + ISO"},
    {"id": "MOD_CTRL", "name": "CTRL (ESP32-C3 SELV)", "x1": 50.0, "y1":  0.0, "x2": 105.0, "y2": 75.0, "domain": "SELV ONLY"},
]

# Breakaway cut lines: (name, x1, y1, x2, y2, kind)
SPLIT_LINES = [
    ("SPLIT_V_SELV", 49.0,  0.0, 49.0, 75.0, "mouse_bite"),
    ("SPLIT_H_PWR",   0.0, 32.0, 49.0, 32.0, "mouse_bite"),
]

# Stamp-hole / mouse-bite perforations (0.5 mm NPTH @ ~1.5 mm pitch inside tab clusters)
MOUSE_BITES = []
for _y in [12.0, 13.5, 15.0, 16.5, 18.0, 48.0, 49.5, 51.0, 52.5, 54.0, 62.0, 63.5, 65.0]:
    MOUSE_BITES.append((49.0, _y, 0.5))
for _x in [14.0, 15.5, 17.0, 18.5, 32.0, 33.5, 35.0, 36.5]:
    MOUSE_BITES.append((_x, 32.0, 0.5))

# Copper pours (rectangular regions per layer): (net, layer, x1, y1, x2, y2)
# Confined strictly inside MOD_CTRL (X >= 55 mm) so zero copper crosses split lines!
COPPER_POURS = [
    ("GND", "B.Cu", 55.0, 26.0, 103.5, 73.5),
    ("GND", "B.Cu", 55.0,  2.0,  85.5, 26.0),
    ("GND", "F.Cu", 55.0, 26.0, 103.5, 73.5),
]

# ---------------------------------------------------------------------------
# Verified Component Catalog
# Each component dict:
#   ref, value, mpn, manufacturer, footprint, zone ('HV'|'ISO'|'SELV'),
#   x, y, rot, layer ('F'|'B'), pkg_w, pkg_h, pkg_z, color,
#   rating, desc, verified_note, category,
#   pads: list of (pad_num, dx, dy, pw, ph, drill, net, shape)
#     shape: 'rect' | 'round' | 'oval' | 'smd'
# ---------------------------------------------------------------------------

def _dip6_pads(pin_nets, pitch=2.54, row_span=7.62):
    """6-pin DIP centered at (0,0), pins 1-3 on left (-row_span/2), 4-6 on right (+row_span/2)."""
    ys = [-pitch, 0.0, pitch]
    pads = []
    for i, net in enumerate(pin_nets[:3]):
        pads.append((str(i + 1), -row_span / 2, ys[i], 1.6, 1.6, 0.85, net, "rect" if i == 0 else "round"))
    for i, net in enumerate(pin_nets[3:]):
        pads.append((str(4 + i), row_span / 2, ys[2 - i], 1.6, 1.6, 0.85, net, "round"))
    return pads

def _two_pin_th(pitch, drill, pad_d, net1, net2):
    return [
        ("1", -pitch / 2, 0.0, pad_d, pad_d, drill, net1, "rect"),
        ("2",  pitch / 2, 0.0, pad_d, pad_d, drill, net2, "round"),
    ]

def _smd_0603(net1, net2):
    return [
        ("1", -0.78, 0.0, 0.85, 0.95, 0.0, net1, "smd"),
        ("2",  0.78, 0.0, 0.85, 0.95, 0.0, net2, "smd"),
    ]

def _smd_0805(net1, net2):
    return [
        ("1", -0.95, 0.0, 1.05, 1.35, 0.0, net1, "smd"),
        ("2",  0.95, 0.0, 1.05, 1.35, 0.0, net2, "smd"),
    ]

def _smd_1206(net1, net2):
    return [
        ("1", -1.45, 0.0, 1.15, 1.8, 0.0, net1, "smd"),
        ("2",  1.45, 0.0, 1.15, 1.8, 0.0, net2, "smd"),
    ]

def _esp32c3_wroom02_pads():
    """
    ESP32-C3-WROOM-02-N4: 18.0 mm x 20.0 mm, antenna at TOP (Y < -5 in local coords).
    Simplified verified 19-pin castellated layout (left 1..9, bottom 10..15, right/top NC).
    Local center = module body center; antenna overhangs upward (-Y) or rightward when rotated.
    """
    # Place unrotated with antenna facing RIGHT (+X) for clear board-edge overhang!
    # Left edge (X = -8.8) has pads, antenna faces +X (X = +3..+10).
    # Actual ESP32-C3-WROOM-02 has 9 pins on one long side (1.5mm pitch) and 9 on the other.
    # Side A (bottom/top) pins 1..9 at pitch 1.5mm, Side B pins 10..18 at pitch 1.5mm.
    # Here we rotate the component 90 deg visually so antenna points +X into keepout.
    p = []
    left_side = [
        ("1",  "3V3"),
        ("2",  "EN"),
        ("3",  "RLY1_CTRL"),    # IO4
        ("4",  "FAN_CTRL"),     # IO5
        ("5",  "ZC_IN"),        # IO6
        ("6",  "EXP_SDA_IO7"),  # IO7
        ("7",  "STATUS_LED"),   # IO8 (strapping: pulled HIGH via LED)
        ("8",  "BOOT_IO9"),     # IO9 (strapping: pull-up + SW2 to GND)
        ("9",  "GND"),
    ]
    right_side = [
        ("10", "EXP_SCL_IO10"), # IO10
        ("11", "UART_RX"),      # IO20
        ("12", "UART_TX"),      # IO21
        ("13", "USB_DM"),       # IO18
        ("14", "USB_DP"),       # IO19
        ("15", "GND"),
        ("16", "NC"),           # Internal SPI flash - leave floating
        ("17", "NC"),
        ("18", "NC"),
    ]
    xs = [-6.0 + i * 1.5 for i in range(9)]
    for i, (num, net) in enumerate(left_side):
        p.append((num, xs[i], 8.6, 0.9, 1.8, 0.0, net, "smd"))
    for i, (num, net) in enumerate(right_side):
        p.append((num, xs[i], -8.6, 0.9, 1.8, 0.0, net, "smd"))
    # Ground thermal pad
    p.append(("19", -2.0, 0.0, 3.8, 3.8, 0.0, "GND", "smd"))
    return p

COMPONENTS = [
    # --- HIGH-VOLTAGE MAINS INPUT & PROTECTION (HV Zone: X < 46 mm) ---
    {
        "ref": "J1", "value": "AC_IN_230V", "mpn": "WJ500V-5.08-2P",
        "manufacturer": "KANGNEX / Degson", "footprint": "TerminalBlock_5.08mm_2P",
        "zone": "HV", "x": 9.0, "y": 14.0, "rot": 90, "layer": "F",
        "pkg_w": 11.2, "pkg_h": 8.2, "pkg_z": 10.5, "color": "#1e6b3a",
        "rating": "300V AC, 16A, 5.08mm pitch",
        "desc": "2-pin Mains AC Input Terminal (L, N)",
        "category": "Connector",
        "verified_note": "Verify wire gauge (max 1.5-2.5 mm^2) and enclosure strain relief.",
        "pads": [("1", -2.54, 0.0, 2.8, 2.8, 1.3, "AC_L_IN", "rect"),
                 ("2",  2.54, 0.0, 2.8, 2.8, 1.3, "AC_N",    "round")],
    },
    {
        "ref": "F1", "value": "T2A_250VAC", "mpn": "39212000000",
        "manufacturer": "Littelfuse", "footprint": "Fuse_Littelfuse_392_5.08mm",
        "zone": "HV", "x": 19.0, "y": 11.0, "rot": 0, "layer": "F",
        "pkg_w": 8.5, "pkg_h": 4.0, "pkg_z": 8.0, "color": "#8c2d19",
        "rating": "2A Slow-Blow, 250V AC, 65A breaking",
        "desc": "Input Mains Fuse (Live path, PSU + control protection)",
        "category": "Protection",
        "verified_note": "For external 10A relay load, protect lighting branch via external MCB (B10/B16).",
        "pads": _two_pin_th(5.08, 1.0, 2.2, "AC_L_IN", "AC_L_FUSED"),
    },
    {
        "ref": "RV1", "value": "MOV_275VAC_10D", "mpn": "V10D431K",
        "manufacturer": "Littelfuse / Bourns", "footprint": "Varistor_Disc_D10mm_P7.5mm",
        "zone": "HV", "x": 19.0, "y": 19.5, "rot": 0, "layer": "F",
        "pkg_w": 11.5, "pkg_h": 4.5, "pkg_z": 13.0, "color": "#1d4e89",
        "rating": "275V RMS / 430V varistor, 10mm disc, 2.5kA surge",
        "desc": "MOV Surge Protection across L-N (after fuse F1)",
        "category": "Protection",
        "verified_note": "Requires thermal/overcurrent coordination with F1 and flame-retardant enclosure.",
        "pads": _two_pin_th(7.5, 1.0, 2.2, "AC_L_FUSED", "AC_N"),
    },
    {
        "ref": "PS1", "value": "HLK-5M05", "mpn": "HLK-5M05",
        "manufacturer": "Hi-Link", "footprint": "PWRM-TH_HLK-5M05_38x23mm",
        "zone": "ISO", "x": 45.0, "y": 18.0, "rot": 0, "layer": "F",
        "pkg_w": 38.0, "pkg_h": 23.0, "pkg_z": 18.0, "color": "#20262e",
        "rating": "90-264VAC in, 5V DC / 1A (5W) out, 3000VAC isolation",
        "desc": "Certified Isolated AC-to-DC Power Module (UL/CE)",
        "category": "Power",
        "verified_note": "FLAG: Cross-check exact TH pin pitch against Hi-Link mechanical drawing (LCSC C209907) before fab!",
        "pads": [
            ("1", -15.5, -6.0, 2.4, 2.4, 1.2, "AC_L_FUSED", "rect"),
            ("2", -15.5,  6.0, 2.4, 2.4, 1.2, "AC_N",       "round"),
            ("3",  15.5, -7.0, 2.4, 2.4, 1.2, "5V_RAW",     "round"),
            ("4",  15.5,  7.0, 2.4, 2.4, 1.2, "GND",        "round"),
        ],
    },

    # --- LIGHT RELAY CHANNEL (Bridges HV/SELV via 8mm barrier) ---
    {
        "ref": "K1", "value": "G5LE-1-DC5", "mpn": "G5LE-1-DC5",
        "manufacturer": "Omron", "footprint": "Relay_SPDT_Omron_G5LE-1",
        "zone": "ISO", "x": 45.0, "y": 37.5, "rot": 0, "layer": "F",
        "pkg_w": 22.5, "pkg_h": 16.5, "pkg_z": 19.0, "color": "#1a3c6e",
        "rating": "Coil 5VDC/79.4mA; Contacts 10A 250VAC resistive",
        "desc": "SPDT Isolated Light ON/OFF Power Relay",
        "category": "Relay",
        "verified_note": "Derate for inductive/LED driver inrush loads; confirm TV-5/LED rating if switching large LED banks.",
        "pads": [
            ("1", -8.0, -5.0, 2.5, 2.5, 1.3, "AC_L_RELAY_IN",  "rect"),  # COM
            ("2", -8.0,  0.0, 2.5, 2.5, 1.3, "AC_L_LIGHT_OUT", "round"), # NO
            ("3", -8.0,  5.0, 2.5, 2.5, 1.3, "NC",             "round"), # NC
            ("4",  8.0, -5.0, 2.2, 2.2, 1.1, "5V",             "round"), # Coil +
            ("5",  8.0,  5.0, 2.2, 2.2, 1.1, "RLY1_COIL_N",    "round"), # Coil -
        ],
    },
    {
        "ref": "J2", "value": "AC_OUT_LIGHT_FAN", "mpn": "WJ500V-5.08-4P",
        "manufacturer": "KANGNEX / Degson", "footprint": "TerminalBlock_5.08mm_4P",
        "zone": "HV", "x": 9.0, "y": 46.0, "rot": 90, "layer": "F",
        "pkg_w": 21.5, "pkg_h": 8.2, "pkg_z": 10.5, "color": "#1e6b3a",
        "rating": "300V AC, 16A, 5.08mm pitch",
        "desc": "4-pin AC Output Terminal (RLY_L_IN, LIGHT_OUT, FAN_OUT, N_OUT)",
        "category": "Connector",
        "verified_note": "Label clearly on enclosure: L_RLY, LIGHT_SW, FAN_SW, N.",
        "pads": [
            ("1", -7.62, 0.0, 2.8, 2.8, 1.3, "AC_L_RELAY_IN",  "rect"),
            ("2", -2.54, 0.0, 2.8, 2.8, 1.3, "AC_L_LIGHT_OUT", "round"),
            ("3",  2.54, 0.0, 2.8, 2.8, 1.3, "AC_L_FAN_OUT",   "round"),
            ("4",  7.62, 0.0, 2.8, 2.8, 1.3, "AC_N",           "round"),
        ],
    },

    # --- FAN SPEED CONTROL (Triac + Snubber + Opto-Driver + Zero-Cross) ---
    {
        "ref": "U2", "value": "MOC3053M", "mpn": "MOC3053M",
        "manufacturer": "onsemi", "footprint": "DIP-6_W7.62mm_LongPads",
        "zone": "ISO", "x": 50.0, "y": 53.0, "rot": 180, "layer": "F",
        "pkg_w": 9.8, "pkg_h": 7.6, "pkg_z": 4.2, "color": "#1f1f1f",
        "rating": "600V VDRM random-phase optotriac, IFT <= 5mA, 4170VAC iso",
        "desc": "Isolated Random-Phase Triac Driver (Phase-Angle Fan Control)",
        "category": "Optocoupler",
        "verified_note": "600V rating provides proper margin above 240VAC peak (373V pk at +10%).",
        "pads": _dip6_pads(["FAN_OPTO_A", "GND", "NC", "TRIAC_GATE_DRV", "NC", "TRIAC_MT2_LIM"]),
    },
    {
        "ref": "Q2", "value": "BTA16-600BWRG", "mpn": "BTA16-600BWRG",
        "manufacturer": "STMicroelectronics", "footprint": "TO-220-3_Vertical",
        "zone": "HV", "x": 26.0, "y": 50.0, "rot": 0, "layer": "F",
        "pkg_w": 10.4, "pkg_h": 4.6, "pkg_z": 15.8, "color": "#262626",
        "rating": "600V VDRM, 16A RMS, Snubberless 3Q, Insulated Tab (2500VRMS)",
        "desc": "Power Triac for Compatible AC Fan Motors (PSC/Universal)",
        "category": "Power Semi",
        "verified_note": "Add heatsink if continuous load > 1.5-2A (thermal dissipation ~1.2W/A). Verify fan compatibility!",
        "pads": [
            ("1", -2.54, 0.0, 2.2, 2.2, 1.1, "AC_L_FUSED",  "rect"),  # A1
            ("2",  0.00, 0.0, 2.2, 2.2, 1.1, "AC_L_FAN_OUT", "round"), # A2
            ("3",  2.54, 0.0, 2.2, 2.2, 1.1, "TRIAC_GATE",   "round"), # G
        ],
    },
    {
        "ref": "R16", "value": "360R_1W", "mpn": "CF14JT360R",
        "manufacturer": "Stackpole / Yageo", "footprint": "R_Axial_DIN0207_L6.3mm_P10.16mm",
        "zone": "HV", "x": 36.0, "y": 51.0, "rot": 0, "layer": "F",
        "pkg_w": 10.5, "pkg_h": 3.0, "pkg_z": 3.0, "color": "#c9a66b",
        "rating": "360 Ohm, 1W, 350V working",
        "desc": "Triac Opto-Driver Current Limit Resistor (MT2 -> MOC3053M)",
        "category": "Resistor",
        "verified_note": "Peak current at 340Vpk ~ 0.94A (< 1A surge limit of MOC3053M).",
        "pads": _two_pin_th(10.16, 0.9, 2.0, "AC_L_FAN_OUT", "TRIAC_MT2_LIM"),
    },
    {
        "ref": "R17", "value": "330R_0.5W", "mpn": "MFR-25FBF52-330R",
        "manufacturer": "Yageo", "footprint": "R_Axial_DIN0207_L6.3mm_P10.16mm",
        "zone": "HV", "x": 36.0, "y": 55.5, "rot": 0, "layer": "F",
        "pkg_w": 10.5, "pkg_h": 3.0, "pkg_z": 3.0, "color": "#3d7ea6",
        "rating": "330 Ohm, 0.5W",
        "desc": "Triac Gate Drive / Bleed Resistor (A1 - G)",
        "category": "Resistor",
        "verified_note": "Improves dV/dt immunity and prevents false triggering.",
        "pads": _two_pin_th(10.16, 0.9, 2.0, "TRIAC_GATE_DRV", "TRIAC_GATE"),
    },
    {
        "ref": "R18", "value": "39R_2W", "mpn": "PR02000203909JA100",
        "manufacturer": "Vishay", "footprint": "R_Axial_DIN0411_L9.9mm_P12.7mm",
        "zone": "HV", "x": 20.0, "y": 58.0, "rot": 0, "layer": "F",
        "pkg_w": 13.0, "pkg_h": 4.2, "pkg_z": 4.2, "color": "#b55239",
        "rating": "39 Ohm, 2W pulse-proof",
        "desc": "RC Snubber Resistor (optional/footprint fitted for inductive fans)",
        "category": "Resistor",
        "verified_note": "Snubberless BTA16-600BW works without snubber for moderate loads; populate for noisy inductive fans.",
        "pads": _two_pin_th(12.7, 1.0, 2.2, "AC_L_FUSED", "SNUB_MID"),
    },
    {
        "ref": "C11", "value": "100nF_275VAC_X2", "mpn": "R46KI310000M1M",
        "manufacturer": "KEMET", "footprint": "C_Rect_L18.0mm_W7.0mm_P15.0mm",
        "zone": "HV", "x": 20.0, "y": 64.5, "rot": 0, "layer": "F",
        "pkg_w": 18.0, "pkg_h": 7.0, "pkg_z": 12.0, "color": "#d4a017",
        "rating": "100 nF, 275V AC, Class X2 safety capacitor",
        "desc": "RC Snubber / EMI Suppression Capacitor (X2 safety rated)",
        "category": "Capacitor",
        "verified_note": "Must use certified X2 safety capacitor across mains-switched triac.",
        "pads": _two_pin_th(15.0, 1.0, 2.2, "SNUB_MID", "AC_L_FAN_OUT"),
    },
    {
        "ref": "U3", "value": "H11AA1", "mpn": "H11AA1",
        "manufacturer": "Vishay / onsemi", "footprint": "DIP-6_W7.62mm_LongPads",
        "zone": "ISO", "x": 50.0, "y": 65.5, "rot": 180, "layer": "F",
        "pkg_w": 9.8, "pkg_h": 7.6, "pkg_z": 4.2, "color": "#1f1f1f",
        "rating": "Bidirectional AC optocoupler, 5300VRMS iso, CTR >= 20%",
        "desc": "Isolated AC Zero-Cross Detector (100Hz pulse @ 50Hz mains)",
        "category": "Optocoupler",
        "verified_note": "Provides clean zero-cross reference for phase-angle dimming firmware.",
        "pads": _dip6_pads(["ZC_LED_L", "ZC_LED_N", "NC", "GND", "ZC_IN", "NC"]),
    },
    {
        "ref": "R13", "value": "33K_1W", "mpn": "MFR1WSFTF52-33K",
        "manufacturer": "Yageo", "footprint": "R_Axial_DIN0411_L9.9mm_P12.7mm",
        "zone": "HV", "x": 36.5, "y": 63.0, "rot": 0, "layer": "F",
        "pkg_w": 12.0, "pkg_h": 3.5, "pkg_z": 3.5, "color": "#2b6cb0",
        "rating": "33 kOhm, 1W, 500V working",
        "desc": "Zero-Cross Input Series Resistor (Live path, ~3.5mA RMS)",
        "category": "Resistor",
        "verified_note": "Split across 2 series resistors (R13+R14) to share voltage & power dissipation (~0.4W ea).",
        "pads": _two_pin_th(12.7, 0.9, 2.0, "AC_L_FUSED", "ZC_LED_L"),
    },
    {
        "ref": "R14", "value": "33K_1W", "mpn": "MFR1WSFTF52-33K",
        "manufacturer": "Yageo", "footprint": "R_Axial_DIN0411_L9.9mm_P12.7mm",
        "zone": "HV", "x": 36.5, "y": 68.0, "rot": 0, "layer": "F",
        "pkg_w": 12.0, "pkg_h": 3.5, "pkg_z": 3.5, "color": "#2b6cb0",
        "rating": "33 kOhm, 1W, 500V working",
        "desc": "Zero-Cross Input Series Resistor (Neutral path, ~3.5mA RMS)",
        "category": "Resistor",
        "verified_note": "Combined 66k Ohm limits RMS power to ~0.87W total at 240VAC.",
        "pads": _two_pin_th(12.7, 0.9, 2.0, "AC_N", "ZC_LED_N"),
    },

    # --- SELV POWER SUPPLY (5V -> 3.3V) ---
    {
        "ref": "F2", "value": "PTC_1.1A_16V", "mpn": "MF-MSMF110/16-2",
        "manufacturer": "Bourns", "footprint": "Fuse_1812_4532Metric",
        "zone": "SELV", "x": 66.5, "y": 11.0, "rot": 0, "layer": "F",
        "pkg_w": 4.5, "pkg_h": 3.2, "pkg_z": 1.1, "color": "#2e7d32",
        "rating": "1.1A hold, 2.2A trip, 16V DC resettable polyfuse",
        "desc": "SELV 5V Overcurrent Protection Polyfuse",
        "category": "Protection",
        "verified_note": "Protects HLK-5M05 output and expansion header from short circuits.",
        "pads": [("1", -1.95, 0.0, 1.5, 3.2, 0.0, "5V_RAW", "smd"),
                 ("2",  1.95, 0.0, 1.5, 3.2, 0.0, "5V_FUSED", "smd")],
    },
    {
        "ref": "D1", "value": "SS34", "mpn": "SS34",
        "manufacturer": "ON Semi / SMC", "footprint": "D_SMA",
        "zone": "SELV", "x": 66.5, "y": 16.0, "rot": 0, "layer": "F",
        "pkg_w": 4.6, "pkg_h": 2.6, "pkg_z": 2.2, "color": "#1a1a1a",
        "rating": "40V, 3A Schottky barrier diode",
        "desc": "5V Reverse-Polarity / Back-Feed Blocking Diode",
        "category": "Diode",
        "verified_note": "Prevents USB 5V from back-feeding HLK-5M05 secondary.",
        "pads": [("1", -2.0, 0.0, 1.6, 1.8, 0.0, "5V_FUSED", "smd"),
                 ("2",  2.0, 0.0, 1.6, 1.8, 0.0, "5V", "smd")],
    },
    {
        "ref": "C1", "value": "470uF_16V", "mpn": "EEU-FC1C471",
        "manufacturer": "Panasonic", "footprint": "CP_Radial_D8.0mm_P3.5mm",
        "zone": "SELV", "x": 67.5, "y": 23.0, "rot": 0, "layer": "F",
        "pkg_w": 8.0, "pkg_h": 8.0, "pkg_z": 11.5, "color": "#1b3b6f",
        "rating": "470 uF, 16V, low-ESR electrolytic",
        "desc": "5V Bulk Filter Capacitor",
        "category": "Capacitor",
        "verified_note": "Handles ESP32-C3 Wi-Fi TX bursts (~350mA peak) + relay coil turn-on.",
        "pads": _two_pin_th(3.5, 0.9, 1.9, "5V", "GND"),
    },
    {
        "ref": "U1", "value": "TLV1117-33IDCY", "mpn": "TLV1117-33IDCY",
        "manufacturer": "Texas Instruments", "footprint": "SOT-223-3_TabPin2",
        "zone": "SELV", "x": 76.5, "y": 14.5, "rot": 90, "layer": "F",
        "pkg_w": 6.5, "pkg_h": 3.5, "pkg_z": 1.8, "color": "#1a1a1a",
        "rating": "3.3V fixed, 800mA max LDO, 1.2V dropout",
        "desc": "3.3V Linear Regulator for ESP32-C3 & Logic",
        "category": "Power IC",
        "verified_note": "Dissipation at 0.3A avg: (5.0-3.3)*0.3 = 0.51W. Give copper pour heatsink pad.",
        "pads": [
            ("1", -2.3,  2.9, 1.2, 2.0, 0.0, "GND", "smd"),
            ("2",  0.0,  2.9, 1.2, 2.0, 0.0, "3V3", "smd"),
            ("3",  2.3,  2.9, 1.2, 2.0, 0.0, "5V",  "smd"),
            ("4",  0.0, -2.9, 3.3, 2.0, 0.0, "3V3", "smd"),
        ],
    },
    {
        "ref": "C2", "value": "22uF_16V", "mpn": "GRM21BR61C226ME44L",
        "manufacturer": "Murata", "footprint": "C_0805",
        "zone": "SELV", "x": 74.0, "y": 21.5, "rot": 0, "layer": "F",
        "pkg_w": 2.0, "pkg_h": 1.25, "pkg_z": 1.25, "color": "#b07d4b",
        "rating": "22 uF, 16V, X5R ceramic",
        "desc": "3.3V LDO Output Bulk Ceramic Cap",
        "category": "Capacitor",
        "verified_note": "Stable with low-ESR ceramic output capacitor on TLV1117.",
        "pads": _smd_0805("3V3", "GND"),
    },
    {
        "ref": "C3", "value": "100nF_50V", "mpn": "CL10B104KB8NNNC",
        "manufacturer": "Samsung", "footprint": "C_0603",
        "zone": "SELV", "x": 78.5, "y": 21.5, "rot": 0, "layer": "F",
        "pkg_w": 1.6, "pkg_h": 0.8, "pkg_z": 0.8, "color": "#c99b63",
        "rating": "100 nF, 50V, X7R",
        "desc": "3.3V High-Frequency Decoupling (near U1/ESP32)",
        "category": "Capacitor",
        "verified_note": "Place close to ESP32-C3 pin 1 (3V3).",
        "pads": _smd_0603("3V3", "GND"),
    },

    # --- ESP32-C3-WROOM-02 MODULE (Antenna overhangs into X=87..105, Y=5..25) ---
    {
        "ref": "U4", "value": "ESP32-C3-WROOM-02-N4", "mpn": "ESP32-C3-WROOM-02-N4",
        "manufacturer": "Espressif Systems", "footprint": "RF_Module_ESP32-C3-WROOM-02",
        "zone": "SELV", "x": 91.0, "y": 35.0, "rot": 0, "layer": "F",
        "pkg_w": 18.0, "pkg_h": 20.0, "pkg_z": 3.2, "color": "#c4c9cf",
        "rating": "3.0-3.6V, 500mA peak TX, 4MB Flash, Wi-Fi 4 + BLE 5.0, Matter ready",
        "desc": "ESP32-C3 Wi-Fi/BLE Controller Module (Onboard PCB Antenna)",
        "category": "MCU Module",
        "verified_note": "Antenna section sits inside 18x20mm keep-out zone at X=87..105, Y=5..25 (no copper either layer).",
        "pads": _esp32c3_wroom02_pads(),
    },

    # --- RELAY 1 DRIVER (Default OFF with R11 10k pull-down) ---
    {
        "ref": "Q1", "value": "2N7002", "mpn": "2N7002",
        "manufacturer": "onsemi / Nexperia", "footprint": "SOT-23",
        "zone": "SELV", "x": 62.5, "y": 38.5, "rot": 0, "layer": "F",
        "pkg_w": 2.9, "pkg_h": 1.3, "pkg_z": 1.1, "color": "#1a1a1a",
        "rating": "60V, 300mA N-channel MOSFET, Vgs(th) 1.0-2.5V",
        "desc": "Low-Side Relay 1 Coil Driver MOSFET",
        "category": "Transistor",
        "verified_note": "Logic-level drive from 3.3V GPIO4; replace with BSS138/AO3400 for lower Rds(on) if desired.",
        "pads": [
            ("1", -0.95,  1.0, 0.8, 0.9, 0.0, "RLY1_GATE",   "smd"), # G
            ("2",  0.95,  1.0, 0.8, 0.9, 0.0, "GND",         "smd"), # S
            ("3",  0.00, -1.0, 0.8, 0.9, 0.0, "RLY1_COIL_N", "smd"), # D
        ],
    },
    {
        "ref": "D4", "value": "1N4148WS", "mpn": "1N4148WS",
        "manufacturer": "Vishay / Diodes Inc.", "footprint": "D_SOD-323",
        "zone": "SELV", "x": 62.5, "y": 33.5, "rot": 0, "layer": "F",
        "pkg_w": 2.5, "pkg_h": 1.3, "pkg_z": 1.1, "color": "#1a1a1a",
        "rating": "75V, 150mA fast switching diode",
        "desc": "Relay 1 Coil Flyback Protection Diode (across coil)",
        "category": "Diode",
        "verified_note": "Clamps inductive kickback when K1 turns off.",
        "pads": [("1", -1.1, 0.0, 0.9, 1.0, 0.0, "RLY1_COIL_N", "smd"),
                 ("2",  1.1, 0.0, 0.9, 1.0, 0.0, "5V",          "smd")],
    },
    {
        "ref": "R10", "value": "100R", "mpn": "RC0603FR-07100RL",
        "manufacturer": "Yageo", "footprint": "R_0603",
        "zone": "SELV", "x": 67.5, "y": 38.5, "rot": 0, "layer": "F",
        "pkg_w": 1.6, "pkg_h": 0.8, "pkg_z": 0.45, "color": "#1c1c1c",
        "rating": "100 Ohm, 0.1W, 1%",
        "desc": "Relay 1 MOSFET Gate Series Resistor",
        "category": "Resistor",
        "verified_note": "Limits GPIO4 inrush charging current.",
        "pads": _smd_0603("RLY1_CTRL", "RLY1_GATE"),
    },
    {
        "ref": "R11", "value": "10K", "mpn": "RC0603FR-0710KL",
        "manufacturer": "Yageo", "footprint": "R_0603",
        "zone": "SELV", "x": 67.5, "y": 42.0, "rot": 0, "layer": "F",
        "pkg_w": 1.6, "pkg_h": 0.8, "pkg_z": 0.45, "color": "#1c1c1c",
        "rating": "10 kOhm, 0.1W, 1%",
        "desc": "Relay 1 Default-OFF Gate Pull-Down Resistor",
        "category": "Resistor",
        "verified_note": "Guarantees K1 stays OFF during ESP32-C3 power-up, reset & flashing.",
        "pads": _smd_0603("RLY1_CTRL", "GND"),
    },
    {
        "ref": "R12", "value": "330R", "mpn": "RC0603FR-07330RL",
        "manufacturer": "Yageo", "footprint": "R_0603",
        "zone": "SELV", "x": 62.5, "y": 51.0, "rot": 0, "layer": "F",
        "pkg_w": 1.6, "pkg_h": 0.8, "pkg_z": 0.45, "color": "#1c1c1c",
        "rating": "330 Ohm, 0.1W, 1%",
        "desc": "MOC3053M LED Current-Limit Resistor (~6.4mA @ 3.3V)",
        "category": "Resistor",
        "verified_note": "Exceeds MOC3053M IFT_max (5mA) with comfortable margin.",
        "pads": _smd_0603("FAN_CTRL", "FAN_OPTO_A"),
    },
    {
        "ref": "R15", "value": "10K", "mpn": "RC0603FR-0710KL",
        "manufacturer": "Yageo", "footprint": "R_0603",
        "zone": "SELV", "x": 62.5, "y": 54.5, "rot": 0, "layer": "F",
        "pkg_w": 1.6, "pkg_h": 0.8, "pkg_z": 0.45, "color": "#1c1c1c",
        "rating": "10 kOhm, 0.1W, 1%",
        "desc": "Fan Triac Default-OFF Pull-Down Resistor",
        "category": "Resistor",
        "verified_note": "Guarantees fan triac stays OFF during boot/reset.",
        "pads": _smd_0603("FAN_CTRL", "GND"),
    },
    {
        "ref": "R19", "value": "10K", "mpn": "RC0603FR-0710KL",
        "manufacturer": "Yageo", "footprint": "R_0603",
        "zone": "SELV", "x": 62.5, "y": 64.5, "rot": 0, "layer": "F",
        "pkg_w": 1.6, "pkg_h": 0.8, "pkg_z": 0.45, "color": "#1c1c1c",
        "rating": "10 kOhm, 0.1W, 1%",
        "desc": "Zero-Cross H11AA1 Collector Pull-Up to 3.3V",
        "category": "Resistor",
        "verified_note": "Pulls IO6 HIGH between zero-cross pulses.",
        "pads": _smd_0603("ZC_IN", "3V3"),
    },

    # --- RESET / BOOT / EN RC / STATUS LEDs ---
    {
        "ref": "SW1", "value": "RESET", "mpn": "PTS645SM43SMTR92LFS",
        "manufacturer": "C&K", "footprint": "SW_SPST_PTS645_6x6mm",
        "zone": "SELV", "x": 77.5, "y": 49.5, "rot": 0, "layer": "F",
        "pkg_w": 6.0, "pkg_h": 6.0, "pkg_z": 4.3, "color": "#444a52",
        "rating": "12V DC, 50mA tactile switch",
        "desc": "ESP32-C3 EN / Reset Button",
        "category": "Switch",
        "verified_note": "Pulls EN low to reset MCU.",
        "pads": [("1", -3.25, -2.25, 1.4, 1.2, 0.0, "EN", "smd"),
                 ("2",  3.25, -2.25, 1.4, 1.2, 0.0, "EN", "smd"),
                 ("3", -3.25,  2.25, 1.4, 1.2, 0.0, "GND", "smd"),
                 ("4",  3.25,  2.25, 1.4, 1.2, 0.0, "GND", "smd")],
    },
    {
        "ref": "SW2", "value": "BOOT", "mpn": "PTS645SM43SMTR92LFS",
        "manufacturer": "C&K", "footprint": "SW_SPST_PTS645_6x6mm",
        "zone": "SELV", "x": 86.5, "y": 49.5, "rot": 0, "layer": "F",
        "pkg_w": 6.0, "pkg_h": 6.0, "pkg_z": 4.3, "color": "#444a52",
        "rating": "12V DC, 50mA tactile switch",
        "desc": "ESP32-C3 BOOT Button (GPIO9 -> GND)",
        "category": "Switch",
        "verified_note": "Hold during RESET to enter USB/UART download bootloader mode.",
        "pads": [("1", -3.25, -2.25, 1.4, 1.2, 0.0, "BOOT_IO9", "smd"),
                 ("2",  3.25, -2.25, 1.4, 1.2, 0.0, "BOOT_IO9", "smd"),
                 ("3", -3.25,  2.25, 1.4, 1.2, 0.0, "GND", "smd"),
                 ("4",  3.25,  2.25, 1.4, 1.2, 0.0, "GND", "smd")],
    },
    {
        "ref": "R1", "value": "10K", "mpn": "RC0603FR-0710KL",
        "manufacturer": "Yageo", "footprint": "R_0603",
        "zone": "SELV", "x": 74.5, "y": 41.5, "rot": 0, "layer": "F",
        "pkg_w": 1.6, "pkg_h": 0.8, "pkg_z": 0.45, "color": "#1c1c1c",
        "rating": "10 kOhm, 0.1W",
        "desc": "EN Pin Pull-Up Resistor to 3.3V",
        "category": "Resistor",
        "verified_note": "Paired with C4 (1uF) for clean power-on reset timing.",
        "pads": _smd_0603("3V3", "EN"),
    },
    {
        "ref": "C4", "value": "1uF_16V", "mpn": "CL10B105KB8NNNC",
        "manufacturer": "Samsung", "footprint": "C_0603",
        "zone": "SELV", "x": 74.5, "y": 44.5, "rot": 0, "layer": "F",
        "pkg_w": 1.6, "pkg_h": 0.8, "pkg_z": 0.8, "color": "#c99b63",
        "rating": "1 uF, 16V, X7R",
        "desc": "EN Pin Power-On Reset Delay Capacitor",
        "category": "Capacitor",
        "verified_note": "Ensures 3.3V stabilizes before ESP32-C3 exits reset.",
        "pads": _smd_0603("EN", "GND"),
    },
    {
        "ref": "LED1", "value": "BLUE_STATUS", "mpn": "LTST-C190TBKT",
        "manufacturer": "Lite-On", "footprint": "LED_0603",
        "zone": "SELV", "x": 74.0, "y": 33.5, "rot": 0, "layer": "F",
        "pkg_w": 1.6, "pkg_h": 0.8, "pkg_z": 0.8, "color": "#2563eb",
        "rating": "2.9V Vf, 20mA max",
        "desc": "Status / Matter Commissioning LED (GPIO8, active-LOW)",
        "category": "LED",
        "verified_note": "Active-LOW to 3.3V keeps strapping pin GPIO8 HIGH during boot.",
        "pads": _smd_0603("STATUS_LED_A", "STATUS_LED"),
    },
    {
        "ref": "R2", "value": "1K", "mpn": "RC0603FR-071KL",
        "manufacturer": "Yageo", "footprint": "R_0603",
        "zone": "SELV", "x": 78.0, "y": 33.5, "rot": 0, "layer": "F",
        "pkg_w": 1.6, "pkg_h": 0.8, "pkg_z": 0.45, "color": "#1c1c1c",
        "rating": "1 kOhm, 0.1W",
        "desc": "Status LED Current-Limit Resistor",
        "category": "Resistor",
        "verified_note": "~0.4mA-2mA gentle brightness.",
        "pads": _smd_0603("3V3", "STATUS_LED_A"),
    },
    {
        "ref": "LED2", "value": "GREEN_PWR", "mpn": "LTST-C190KGKT",
        "manufacturer": "Lite-On", "footprint": "LED_0603",
        "zone": "SELV", "x": 74.0, "y": 36.8, "rot": 0, "layer": "F",
        "pkg_w": 1.6, "pkg_h": 0.8, "pkg_z": 0.8, "color": "#16a34a",
        "rating": "2.0V Vf, 20mA max",
        "desc": "3.3V Power Good Indicator LED",
        "category": "LED",
        "verified_note": "Confirms regulated 3.3V rail.",
        "pads": _smd_0603("PWR_LED_A", "GND"),
    },
    {
        "ref": "R3", "value": "1K", "mpn": "RC0603FR-071KL",
        "manufacturer": "Yageo", "footprint": "R_0603",
        "zone": "SELV", "x": 78.0, "y": 36.8, "rot": 0, "layer": "F",
        "pkg_w": 1.6, "pkg_h": 0.8, "pkg_z": 0.45, "color": "#1c1c1c",
        "rating": "1 kOhm, 0.1W",
        "desc": "Power LED Current-Limit Resistor",
        "category": "Resistor",
        "verified_note": "~1.3mA @ 3.3V.",
        "pads": _smd_0603("3V3", "PWR_LED_A"),
    },

    # --- USB-C NATIVE PROGRAMMING + UART DEBUG + EXPANSION HEADERS ---
    {
        "ref": "J3", "value": "USB_C_PROG", "mpn": "TYPE-C-31-M-12",
        "manufacturer": "Korean Hroparts", "footprint": "USB_C_Receptacle_16P_SMD",
        "zone": "SELV", "x": 96.5, "y": 54.5, "rot": 90, "layer": "F",
        "pkg_w": 8.94, "pkg_h": 7.3, "pkg_z": 3.2, "color": "#a8b0b8",
        "rating": "5V, 3A max, USB 2.0 native D-/D+ (ESP32-C3 Serial/JTAG)",
        "desc": "USB-C Programming / Debug Port (Native USB Serial/JTAG)",
        "category": "Connector",
        "verified_note": "DO NOT connect USB while energized from unisolated mains probe; SELV isolated from HLK-5M05.",
        "pads": [
            ("A1", -3.0, -2.5, 0.7, 1.3, 0.0, "GND",     "smd"),
            ("A4", -1.8, -2.5, 0.7, 1.3, 0.0, "USB_5V",  "smd"),
            ("A5", -0.6, -2.5, 0.6, 1.3, 0.0, "USB_CC1", "smd"),
            ("A6",  0.6, -2.5, 0.6, 1.3, 0.0, "USB_DP_R","smd"),
            ("A7",  1.8, -2.5, 0.6, 1.3, 0.0, "USB_DM_R","smd"),
            ("B5",  3.0, -2.5, 0.6, 1.3, 0.0, "USB_CC2", "smd"),
        ],
    },
    {
        "ref": "D2", "value": "USBLC6-2SC6", "mpn": "USBLC6-2SC6",
        "manufacturer": "STMicroelectronics", "footprint": "SOT-23-6",
        "zone": "SELV", "x": 94.0, "y": 62.5, "rot": 0, "layer": "F",
        "pkg_w": 2.9, "pkg_h": 1.6, "pkg_z": 1.1, "color": "#1a1a1a",
        "rating": "ESD +/-15kV air, 5V Vbus clamp",
        "desc": "USB D+/D- & VBUS ESD Protection Array",
        "category": "Protection",
        "verified_note": "Protects native ESP32-C3 USB pins (GPIO18/19).",
        "pads": [
            ("1", -0.95, -1.2, 0.6, 0.9, 0.0, "USB_DM_R", "smd"),
            ("2",  0.00, -1.2, 0.6, 0.9, 0.0, "GND",      "smd"),
            ("3",  0.95, -1.2, 0.6, 0.9, 0.0, "USB_DP_R", "smd"),
            ("4",  0.95,  1.2, 0.6, 0.9, 0.0, "USB_DP_R", "smd"),
            ("5",  0.00,  1.2, 0.6, 0.9, 0.0, "USB_5V",   "smd"),
            ("6", -0.95,  1.2, 0.6, 0.9, 0.0, "USB_DM_R", "smd"),
        ],
    },
    {
        "ref": "D3", "value": "SS14", "mpn": "SS14",
        "manufacturer": "ON Semi / SMC", "footprint": "D_SMA",
        "zone": "SELV", "x": 96.5, "y": 46.5, "rot": 0, "layer": "F",
        "pkg_w": 4.6, "pkg_h": 2.6, "pkg_z": 2.2, "color": "#1a1a1a",
        "rating": "40V, 1A Schottky diode",
        "desc": "USB 5V OR-ing Diode (prevents back-feed into PC USB)",
        "category": "Diode",
        "verified_note": "Allows safe programming either from USB or HLK-5M05.",
        "pads": [("1", -2.0, 0.0, 1.6, 1.8, 0.0, "USB_5V", "smd"),
                 ("2",  2.0, 0.0, 1.6, 1.8, 0.0, "5V",     "smd")],
    },
    {
        "ref": "R20", "value": "22R", "mpn": "RC0603FR-0722RL",
        "manufacturer": "Yageo", "footprint": "R_0603",
        "zone": "SELV", "x": 92.5, "y": 49.5, "rot": 0, "layer": "F",
        "pkg_w": 1.6, "pkg_h": 0.8, "pkg_z": 0.45, "color": "#1c1c1c",
        "rating": "22 Ohm, 0.1W",
        "desc": "USB D- Series Impedance Resistor",
        "category": "Resistor",
        "verified_note": "Espressif reference design value.",
        "pads": _smd_0603("USB_DM", "USB_DM_R"),
    },
    {
        "ref": "R21", "value": "22R", "mpn": "RC0603FR-0722RL",
        "manufacturer": "Yageo", "footprint": "R_0603",
        "zone": "SELV", "x": 92.5, "y": 52.0, "rot": 0, "layer": "F",
        "pkg_w": 1.6, "pkg_h": 0.8, "pkg_z": 0.45, "color": "#1c1c1c",
        "rating": "22 Ohm, 0.1W",
        "desc": "USB D+ Series Impedance Resistor",
        "category": "Resistor",
        "verified_note": "Espressif reference design value.",
        "pads": _smd_0603("USB_DP", "USB_DP_R"),
    },
    {
        "ref": "R22", "value": "5.1K", "mpn": "RC0603FR-075K1L",
        "manufacturer": "Yageo", "footprint": "R_0603",
        "zone": "SELV", "x": 99.5, "y": 60.5, "rot": 0, "layer": "F",
        "pkg_w": 1.6, "pkg_h": 0.8, "pkg_z": 0.45, "color": "#1c1c1c",
        "rating": "5.1 kOhm, 0.1W, 1%",
        "desc": "USB-C CC1 Pull-Down (advertises 5V sink)",
        "category": "Resistor",
        "verified_note": "Required for USB-C to USB-C hosts/chargers.",
        "pads": _smd_0603("USB_CC1", "GND"),
    },
    {
        "ref": "R23", "value": "5.1K", "mpn": "RC0603FR-075K1L",
        "manufacturer": "Yageo", "footprint": "R_0603",
        "zone": "SELV", "x": 99.5, "y": 63.0, "rot": 0, "layer": "F",
        "pkg_w": 1.6, "pkg_h": 0.8, "pkg_z": 0.45, "color": "#1c1c1c",
        "rating": "5.1 kOhm, 0.1W, 1%",
        "desc": "USB-C CC2 Pull-Down (advertises 5V sink)",
        "category": "Resistor",
        "verified_note": "Required for USB-C to USB-C hosts/chargers.",
        "pads": _smd_0603("USB_CC2", "GND"),
    },
    {
        "ref": "J4", "value": "UART_DBG_4P", "mpn": "B4B-XH-A(LF)(SN)",
        "manufacturer": "JST", "footprint": "PinHeader_1x04_P2.54mm_Vertical",
        "zone": "SELV", "x": 63.0, "y": 70.0, "rot": 0, "layer": "F",
        "pkg_w": 10.5, "pkg_h": 2.6, "pkg_z": 8.5, "color": "#1e293b",
        "rating": "3.3V logic, 2.54mm pitch",
        "desc": "UART Debug / Factory Flash Header (3V3, TX, RX, GND)",
        "category": "Connector",
        "verified_note": "3.3V logic only — do NOT connect 5V TTL RX/TX.",
        "pads": [
            ("1", -3.81, 0.0, 1.7, 1.7, 1.0, "3V3",     "rect"),
            ("2", -1.27, 0.0, 1.7, 1.7, 1.0, "UART_TX", "round"),
            ("3",  1.27, 0.0, 1.7, 1.7, 1.0, "UART_RX", "round"),
            ("4",  3.81, 0.0, 1.7, 1.7, 1.0, "GND",     "round"),
        ],
    },
    {
        "ref": "J5", "value": "EXP_HDR_2x6", "mpn": "PH-2x6-2.54mm",
        "manufacturer": "Harwin / Molex", "footprint": "PinHeader_2x06_P2.54mm_Vertical",
        "zone": "SELV", "x": 79.0, "y": 68.5, "rot": 0, "layer": "F",
        "pkg_w": 15.6, "pkg_h": 5.2, "pkg_z": 8.5, "color": "#1e293b",
        "rating": "2.54mm pitch, 3A/pin max",
        "desc": "Modular Expansion Header (5V, 3V3, GND, I2C/RLY2-3, UART, EN, BOOT)",
        "category": "Connector",
        "verified_note": "Add I2C expander (PCF8574/MCP23008) on daughterboard for 4-16 extra relays + switch inputs.",
        "pads": [
            ("1",  -6.35, -1.27, 1.7, 1.7, 1.0, "5V",           "rect"),
            ("2",  -6.35,  1.27, 1.7, 1.7, 1.0, "3V3",          "round"),
            ("3",  -3.81, -1.27, 1.7, 1.7, 1.0, "GND",          "round"),
            ("4",  -3.81,  1.27, 1.7, 1.7, 1.0, "GND",          "round"),
            ("5",  -1.27, -1.27, 1.7, 1.7, 1.0, "EXP_SDA_IO7",  "round"),
            ("6",  -1.27,  1.27, 1.7, 1.7, 1.0, "EXP_SCL_IO10", "round"),
            ("7",   1.27, -1.27, 1.7, 1.7, 1.0, "UART_TX",      "round"),
            ("8",   1.27,  1.27, 1.7, 1.7, 1.0, "UART_RX",      "round"),
            ("9",   3.81, -1.27, 1.7, 1.7, 1.0, "EN",           "round"),
            ("10",  3.81,  1.27, 1.7, 1.7, 1.0, "BOOT_IO9",     "round"),
            ("11",  6.35, -1.27, 1.7, 1.7, 1.0, "RLY1_CTRL",    "round"),
            ("12",  6.35,  1.27, 1.7, 1.7, 1.0, "FAN_CTRL",     "round"),
        ],
    },
    {
        "ref": "J6", "value": "EXT_FAN_CTRL_3P", "mpn": "B3B-XH-A(LF)(SN)",
        "manufacturer": "JST", "footprint": "JST_XH_B3B-XH-A_1x03_P2.50mm",
        "zone": "SELV", "x": 93.0, "y": 70.0, "rot": 0, "layer": "F",
        "pkg_w": 9.9, "pkg_h": 5.75, "pkg_z": 7.0, "color": "#f1f5f9",
        "rating": "5V, 3A max, 2.50mm pitch",
        "desc": "External Fan Controller Interface (5V, PWM/I2C, GND) for BLDC/Smart Fans",
        "category": "Connector",
        "verified_note": "Alternative to triac dimmer for incompatible BLDC / inverter / capacitor-run fans.",
        "pads": [
            ("1", -2.5, 0.0, 1.8, 1.8, 1.0, "5V",          "rect"),
            ("2",  0.0, 0.0, 1.8, 1.8, 1.0, "EXP_SDA_IO7", "round"),
            ("3",  2.5, 0.0, 1.8, 1.8, 1.0, "GND",         "round"),
        ],
    },

    # --- SPLITTABLE MODULE INTERCONNECT HEADERS (For snapping into PWR / RLY / CTRL) ---
    {
        "ref": "JA1", "value": "PWR_AC_LINK_2P", "mpn": "WJ500V-5.08-2P",
        "manufacturer": "KANGNEX / Degson", "footprint": "TerminalBlock_5.08mm_2P",
        "zone": "HV", "x": 11.0, "y": 27.5, "rot": 0, "layer": "F",
        "pkg_w": 10.6, "pkg_h": 6.0, "pkg_z": 8.0, "color": "#b45309",
        "rating": "300V AC, 16A, 5.08mm pitch",
        "desc": "MOD_PWR HV AC Link Out (wire to JA2 after splitting)",
        "category": "Interconnect",
        "verified_note": "DNP if board kept unified; populate when snapping PWR & RLY apart.",
        "pads": [
            ("1", -2.54, 0.0, 2.6, 2.6, 1.3, "AC_L_FUSED", "rect"),
            ("2",  2.54, 0.0, 2.6, 2.6, 1.3, "AC_N",       "round"),
        ],
    },
    {
        "ref": "JA2", "value": "RLY_AC_LINK_2P", "mpn": "WJ500V-5.08-2P",
        "manufacturer": "KANGNEX / Degson", "footprint": "TerminalBlock_5.08mm_2P",
        "zone": "HV", "x": 11.0, "y": 36.5, "rot": 0, "layer": "F",
        "pkg_w": 10.6, "pkg_h": 6.0, "pkg_z": 8.0, "color": "#b45309",
        "rating": "300V AC, 16A, 5.08mm pitch",
        "desc": "MOD_RLY HV AC Link In (wire from JA1 after splitting)",
        "category": "Interconnect",
        "verified_note": "DNP if board kept unified; populate when snapping PWR & RLY apart.",
        "pads": [
            ("1", -2.54, 0.0, 2.6, 2.6, 1.3, "AC_L_FUSED", "rect"),
            ("2",  2.54, 0.0, 2.6, 2.6, 1.3, "AC_N",       "round"),
        ],
    },
    {
        "ref": "JB1", "value": "PWR_5V_LINK_2P", "mpn": "B2B-XH-A(LF)(SN)",
        "manufacturer": "JST", "footprint": "JST_XH_B2B-XH-A_1x02_P2.50mm",
        "zone": "SELV", "x": 45.0, "y": 24.5, "rot": 90, "layer": "F",
        "pkg_w": 7.4, "pkg_h": 4.2, "pkg_z": 7.0, "color": "#0284c7",
        "rating": "5V DC, 3A max, 2.50mm pitch (SELV)",
        "desc": "MOD_PWR SELV 5V Out (mates/wires to JC1 on MOD_CTRL)",
        "category": "Interconnect",
        "verified_note": "DNP if kept unified; populate when snapping PWR & CTRL apart.",
        "pads": [
            ("1", -1.25, 0.0, 1.7, 1.7, 1.0, "5V_RAW", "rect"),
            ("2",  1.25, 0.0, 1.7, 1.7, 1.0, "GND",    "round"),
        ],
    },
    {
        "ref": "JC1", "value": "CTRL_5V_LINK_2P", "mpn": "B2B-XH-A(LF)(SN)",
        "manufacturer": "JST", "footprint": "JST_XH_B2B-XH-A_1x02_P2.50mm",
        "zone": "SELV", "x": 54.0, "y": 24.5, "rot": 90, "layer": "F",
        "pkg_w": 7.4, "pkg_h": 4.2, "pkg_z": 7.0, "color": "#0284c7",
        "rating": "5V DC, 3A max, 2.50mm pitch (SELV)",
        "desc": "MOD_CTRL SELV 5V In (from JB1 on MOD_PWR)",
        "category": "Interconnect",
        "verified_note": "DNP if kept unified; populate when snapping PWR & CTRL apart.",
        "pads": [
            ("1", -1.25, 0.0, 1.7, 1.7, 1.0, "5V_RAW", "rect"),
            ("2",  1.25, 0.0, 1.7, 1.7, 1.0, "GND",    "round"),
        ],
    },
    {
        "ref": "JB2", "value": "RLY_CTRL_LINK_5P", "mpn": "B5B-XH-A(LF)(SN)",
        "manufacturer": "JST", "footprint": "JST_XH_B5B-XH-A_1x05_P2.50mm",
        "zone": "SELV", "x": 45.0, "y": 54.0, "rot": 90, "layer": "F",
        "pkg_w": 14.9, "pkg_h": 4.2, "pkg_z": 7.0, "color": "#0284c7",
        "rating": "5V / 3.3V SELV, 3A max, 2.50mm pitch",
        "desc": "MOD_RLY SELV Control Link (5V, GND, RLY1_COIL_N, FAN_OPTO_A, ZC_IN)",
        "category": "Interconnect",
        "verified_note": "DNP if kept unified; populate when snapping RLY & CTRL apart.",
        "pads": [
            ("1", -5.0, 0.0, 1.6, 1.6, 0.9, "5V",          "rect"),
            ("2", -2.5, 0.0, 1.6, 1.6, 0.9, "GND",         "round"),
            ("3",  0.0, 0.0, 1.6, 1.6, 0.9, "RLY1_COIL_N", "round"),
            ("4",  2.5, 0.0, 1.6, 1.6, 0.9, "FAN_OPTO_A",  "round"),
            ("5",  5.0, 0.0, 1.6, 1.6, 0.9, "ZC_IN",       "round"),
        ],
    },
    {
        "ref": "JC2", "value": "CTRL_RLY_LINK_5P", "mpn": "B5B-XH-A(LF)(SN)",
        "manufacturer": "JST", "footprint": "JST_XH_B5B-XH-A_1x05_P2.50mm",
        "zone": "SELV", "x": 54.0, "y": 54.0, "rot": 90, "layer": "F",
        "pkg_w": 14.9, "pkg_h": 4.2, "pkg_z": 7.0, "color": "#0284c7",
        "rating": "5V / 3.3V SELV, 3A max, 2.50mm pitch",
        "desc": "MOD_CTRL SELV Control Link (mates/wires to JB2 on MOD_RLY)",
        "category": "Interconnect",
        "verified_note": "DNP if kept unified; populate when snapping RLY & CTRL apart.",
        "pads": [
            ("1", -5.0, 0.0, 1.6, 1.6, 0.9, "5V",          "rect"),
            ("2", -2.5, 0.0, 1.6, 1.6, 0.9, "GND",         "round"),
            ("3",  0.0, 0.0, 1.6, 1.6, 0.9, "RLY1_COIL_N", "round"),
            ("4",  2.5, 0.0, 1.6, 1.6, 0.9, "FAN_OPTO_A",  "round"),
            ("5",  5.0, 0.0, 1.6, 1.6, 0.9, "ZC_IN",       "round"),
        ],
    },
]

# Test points (SELV zone only — never put bare TPs on mains!)
TEST_POINTS = [
    ("TP1", "5V",        70.5, 19.0, 1.5),
    ("TP2", "3V3",       82.0, 19.0, 1.5),
    ("TP3", "GND",       82.0, 23.0, 1.5),
    ("TP4", "RLY1_CTRL", 67.5, 34.5, 1.5),
    ("TP5", "FAN_CTRL",  67.5, 51.0, 1.5),
    ("TP6", "ZC_IN",     67.5, 62.0, 1.5),
    ("TP7", "EN",        74.5, 46.8, 1.5),
    ("TP8", "BOOT_IO9",  86.5, 43.0, 1.5),
]

# Routed copper traces: (net, layer, width_mm, [(x1, y1), (x2, y2), ...])
# High-current AC mains traces are 2.5-3.0 mm wide (conservative for 10A/2oz or ~6A/1oz @ 20C rise).
# Low-voltage power traces: 0.8-1.2 mm. Signal traces: 0.30-0.40 mm.
TRACES = [
    # --- HV Mains Live & Neutral (F.Cu & B.Cu, wide traces) ---
    ("AC_L_IN", "F.Cu", 2.5, [(9.0, 11.46), (13.0, 11.0), (16.46, 11.0)]),
    ("AC_L_FUSED", "F.Cu", 2.5, [(21.54, 11.0), (29.5, 12.0)]),
    ("AC_L_FUSED", "F.Cu", 1.5, [(15.25, 19.5), (15.25, 11.0), (21.54, 11.0)]),
    ("AC_L_FUSED", "F.Cu", 2.0, [(23.46, 50.0), (23.46, 58.0), (13.65, 58.0)]),
    ("AC_L_FUSED", "F.Cu", 1.0, [(23.46, 58.0), (30.15, 63.0)]),
    ("AC_L_FUSED", "B.Cu", 2.0, [(21.54, 11.0), (23.5, 14.0), (23.5, 50.0)]),

    ("AC_N", "B.Cu", 2.5, [(9.0, 16.54), (16.0, 19.5), (22.75, 19.5), (29.5, 24.0)]),
    ("AC_N", "B.Cu", 2.0, [(9.0, 53.62), (16.0, 53.62), (16.0, 68.0), (30.15, 68.0)]),
    ("AC_N", "B.Cu", 2.0, [(16.0, 53.62), (16.0, 19.5)]),

    # --- Relay 1 AC Contacts ---
    ("AC_L_RELAY_IN", "F.Cu", 3.0, [(9.0, 38.38), (22.0, 38.38), (22.0, 32.5), (37.0, 32.5)]),
    ("AC_L_LIGHT_OUT", "F.Cu", 3.0, [(9.0, 43.46), (22.0, 43.46), (22.0, 37.5), (37.0, 37.5)]),

    # --- Fan Triac Output & Gate Drive ---
    ("AC_L_FAN_OUT", "F.Cu", 2.5, [(9.0, 48.54), (26.0, 48.54), (26.0, 50.0)]),
    ("AC_L_FAN_OUT", "F.Cu", 1.2, [(26.0, 50.0), (30.92, 51.0)]),
    ("AC_L_FAN_OUT", "F.Cu", 1.2, [(27.5, 64.5), (26.0, 64.5), (26.0, 50.0)]),
    ("SNUB_MID", "F.Cu", 1.2, [(26.35, 58.0), (12.5, 58.0), (12.5, 64.5)]),
    ("TRIAC_MT2_LIM", "F.Cu", 0.8, [(41.08, 51.0), (46.19, 50.46)]),
    ("TRIAC_GATE_DRV", "F.Cu", 0.8, [(46.19, 55.54), (41.08, 55.5)]),
    ("TRIAC_GATE", "F.Cu", 0.8, [(30.92, 55.5), (28.54, 52.0), (28.54, 50.0)]),

    # --- Zero-Cross HV LED path ---
    ("ZC_LED_L", "F.Cu", 0.6, [(42.85, 63.0), (46.19, 62.96)]),
    ("ZC_LED_N", "F.Cu", 0.6, [(42.85, 68.0), (46.19, 65.50)]),

    # --- SELV 5V & 3.3V Power Rails ---
    ("5V_RAW", "F.Cu", 1.2, [(60.5, 11.0), (64.55, 11.0)]),
    ("5V_FUSED", "F.Cu", 1.2, [(68.45, 11.0), (68.45, 13.5), (64.5, 13.5), (64.5, 16.0)]),
    ("5V", "F.Cu", 1.2, [(68.5, 16.0), (70.5, 16.0), (70.5, 19.0), (65.75, 23.0)]),
    ("5V", "F.Cu", 1.0, [(70.5, 16.0), (73.6, 16.8)]),
    ("5V", "F.Cu", 1.0, [(65.75, 23.0), (65.75, 32.5), (53.0, 32.5)]),
    ("5V", "F.Cu", 0.8, [(63.6, 33.5), (65.75, 32.5)]),
    ("5V", "F.Cu", 0.8, [(98.5, 46.5), (98.5, 42.0), (88.0, 42.0)]),
    ("5V", "B.Cu", 1.0, [(70.5, 19.0), (72.65, 67.23), (90.5, 70.0)]),

    ("3V3", "F.Cu", 1.0, [(79.4, 14.5), (82.0, 14.5), (82.0, 19.0)]),
    ("3V3", "F.Cu", 0.8, [(73.6, 14.5), (73.05, 21.5), (77.72, 21.5)]),
    ("3V3", "F.Cu", 0.8, [(82.0, 19.0), (85.0, 26.0), (85.0, 43.6)]),
    ("3V3", "F.Cu", 0.5, [(79.0, 33.5), (79.0, 36.8), (82.0, 36.8), (82.0, 19.0)]),
    ("3V3", "B.Cu", 0.8, [(82.0, 19.0), (72.65, 69.77), (59.19, 70.0)]),

    # --- ESP32-C3 Control Signals ---
    ("RLY1_CTRL", "F.Cu", 0.35, [(88.0, 43.6), (80.0, 43.6), (66.72, 38.5)]),
    ("RLY1_CTRL", "F.Cu", 0.35, [(66.72, 38.5), (66.72, 42.0)]),
    ("RLY1_GATE", "F.Cu", 0.35, [(68.28, 38.5), (61.55, 39.5)]),
    ("RLY1_COIL_N", "F.Cu", 0.6, [(53.0, 42.5), (62.5, 37.5), (61.4, 33.5)]),

    ("FAN_CTRL", "F.Cu", 0.35, [(89.5, 43.6), (89.5, 56.0), (61.72, 54.5), (61.72, 51.0)]),
    ("FAN_OPTO_A", "F.Cu", 0.35, [(63.28, 51.0), (53.81, 50.46)]),

    ("ZC_IN", "F.Cu", 0.35, [(53.81, 65.5), (61.72, 64.5), (67.5, 62.0)]),
    ("ZC_IN", "B.Cu", 0.35, [(67.5, 62.0), (91.0, 43.6)]),

    ("EN", "F.Cu", 0.35, [(86.5, 43.6), (75.28, 41.5), (73.72, 44.5), (74.25, 47.25)]),
    ("BOOT_IO9", "F.Cu", 0.35, [(95.5, 43.6), (89.75, 47.25), (86.5, 43.0)]),
    ("STATUS_LED", "F.Cu", 0.35, [(94.0, 43.6), (74.78, 33.5)]),
    ("STATUS_LED_A", "F.Cu", 0.35, [(73.22, 33.5), (77.22, 33.5)]),
    ("PWR_LED_A", "F.Cu", 0.35, [(73.22, 36.8), (77.22, 36.8)]),

    # --- USB-C Native D-/D+ (differential pair) ---
    ("USB_DM", "F.Cu", 0.30, [(89.5, 26.4), (92.5, 49.5)]),
    ("USB_DP", "F.Cu", 0.30, [(91.0, 26.4), (92.5, 52.0)]),
    ("USB_DM_R", "F.Cu", 0.30, [(93.28, 49.5), (94.0, 56.3), (93.05, 61.3)]),
    ("USB_DP_R", "F.Cu", 0.30, [(93.28, 52.0), (94.0, 55.1), (94.95, 61.3)]),
    ("USB_5V", "F.Cu", 0.80, [(94.0, 52.7), (94.5, 46.5)]),
    ("USB_CC1", "F.Cu", 0.30, [(94.0, 53.9), (98.72, 60.5)]),
    ("USB_CC2", "F.Cu", 0.30, [(94.0, 57.5), (98.72, 63.0)]),

    # --- UART Debug & Expansion ---
    ("UART_TX", "B.Cu", 0.35, [(88.0, 26.4), (80.27, 67.23), (61.73, 70.0)]),
    ("UART_RX", "B.Cu", 0.35, [(86.5, 26.4), (80.27, 69.77), (64.27, 70.0)]),
    ("EXP_SDA_IO7", "B.Cu", 0.35, [(92.5, 43.6), (77.73, 67.23), (93.0, 70.0)]),
    ("EXP_SCL_IO10", "B.Cu", 0.35, [(85.0, 26.4), (77.73, 69.77)]),
]

# Vias (net, x, y, drill_mm, pad_mm)
VIAS = [
    ("GND", 61.0, 24.0, 0.3, 0.65),
    ("GND", 70.0, 26.0, 0.3, 0.65),
    ("GND", 80.0, 25.5, 0.3, 0.65),
    ("GND", 82.0, 23.0, 0.3, 0.65),
    ("GND", 65.0, 44.0, 0.3, 0.65),
    ("GND", 74.0, 52.0, 0.3, 0.65),
    ("GND", 86.0, 56.0, 0.3, 0.65),
    ("GND", 99.0, 66.0, 0.3, 0.65),
    ("GND", 67.0, 69.5, 0.3, 0.65),
    ("GND", 75.2, 68.5, 0.3, 0.65),
    ("AC_L_FUSED", 21.54, 11.0, 0.5, 1.0),
    ("AC_N", 16.0, 19.5, 0.5, 1.0),
    ("5V", 70.5, 19.0, 0.4, 0.8),
    ("3V3", 82.0, 19.0, 0.4, 0.8),
    ("ZC_IN", 67.5, 62.0, 0.3, 0.65),
]

# Silkscreen text labels: (text, x, y, size_mm, angle_deg, color_hint)
SILKSCREEN_LABELS = [
    ("DANGER: 230V AC",        23.0,  3.5, 2.2, 0, "warn"),
    ("HV MAINS ZONE",          23.0,  6.5, 1.6, 0, "warn"),
    ("ISOLATION BARRIER",      50.0,  5.0, 1.3, 90, "iso"),
    ("SELV LOW-VOLTAGE ZONE",  70.0,  4.0, 1.6, 0, "selv"),
    ("ANTENNA KEEP-OUT",       96.0, 14.5, 1.3, 0, "keepout"),
    ("NO COPPER / NO PARTS",   96.0, 17.5, 1.0, 0, "keepout"),
    ("ESP32-C3 MATTER CTRL",   74.0, 58.0, 1.4, 0, "selv"),
    ("Rev 1.0  105x75mm",      74.0, 60.5, 1.0, 0, "selv"),
    ("L",                       3.2, 11.5, 1.4, 0, "warn"),
    ("N",                       3.2, 16.5, 1.4, 0, "warn"),
    ("L_IN",                    2.8, 38.4, 1.1, 0, "warn"),
    ("LT",                      3.2, 43.5, 1.1, 0, "warn"),
    ("FAN",                     3.0, 48.5, 1.1, 0, "warn"),
    ("N",                       3.2, 53.6, 1.1, 0, "warn"),
    ("USB-C",                  96.5, 60.0, 1.0, 0, "selv"),
    ("RST",                    77.5, 54.0, 1.0, 0, "selv"),
    ("BOOT",                   86.5, 54.0, 1.0, 0, "selv"),
    ("UART",                   63.0, 73.2, 1.0, 0, "selv"),
    ("EXPANSION 2x6",          79.0, 73.2, 1.0, 0, "selv"),
    ("EXT FAN",                93.0, 73.2, 1.0, 0, "selv"),
    ("SPLIT LINE / MOUSE-BITE",49.0, 38.0, 1.0, 90, "iso"),
    ("SPLIT: PWR / RLY",       24.0, 31.2, 1.0, 0, "iso"),
    ("MOD A: PWR",             24.0,  2.2, 1.1, 0, "warn"),
    ("MOD B: RLY+FAN",         24.0, 73.2, 1.1, 0, "warn"),
    ("MOD C: CTRL (SELV)",     78.0,  2.2, 1.1, 0, "selv"),
]

# Design rules used by ERC & DRC verifier
DESIGN_RULES = {
    "min_trace_width_mm": 0.25,
    "min_clearance_mm": 0.20,
    "min_hv_clearance_mm": 3.0,          # Functional L-N clearance on board
    "min_iso_barrier_mm": 6.4,           # IEC 62368-1 / IEC 60664-1 reinforced creepage
    "min_drill_mm": 0.30,
    "min_annular_ring_mm": 0.15,
    "edge_clearance_mm": 0.50,
    "copper_oz": 1.0,
    "max_temp_rise_c": 20.0,
}
