<p align="center">
  <img src="docs/github_header_banner.jpg" alt="Matter Smart Home Controller PCB — ESP32-C3 Modular Stackable Design" width="100%">
</p>

<h1 align="center">ESP32-C3 Modular Matter Smart Home Controller PCB</h1>

<p align="center">
  <strong>Open Hardware • EasyEDA Standard • 100% Through-Hole (Zero SMD) • Matter over Wi-Fi &amp; BLE 5.0 Ready</strong>
</p>

<p align="center">
  <img alt="Platform" src="https://img.shields.io/badge/MCU-ESP32--C3-007ACC?style=flat-square&logo=espressif">
  <img alt="Protocol" src="https://img.shields.io/badge/Protocol-Matter%20over%20Wi--Fi%20%2B%20BLE-22c55e?style=flat-square">
  <img alt="EDA" src="https://img.shields.io/badge/EDA-EasyEDA%20Standard-3b82f6?style=flat-square">
  <img alt="DRC" src="https://img.shields.io/badge/DRC%20Errors-0-16a34a?style=flat-square">
  <img alt="Assembly" src="https://img.shields.io/badge/Soldering-100%25%20Through--Hole-f59e0b?style=flat-square">
</p>

---

> **⚠️ HIGH-VOLTAGE SAFETY DISCLAIMER**
> Several boards in this repository switch **220–240 V AC mains**, which can cause **fatal electric shock or fire**.
> - **Never** use non-isolated power supplies (e.g., `LNK304` or capacitive droppers) on boards with exposed pin headers or USB ports.
> - **Always** power the SELV controller via a **transformer-isolated `5 V` SMPS** (`HLK-PM01`, `HLK-2M05`, or an insulated flyback module).
> - **Always** add an appropriately rated **fuse (`T2A`) + `MOV` (`10D431K`)** upstream on `AC IN` and enclose mains PCBs inside a **non-conductive flame-retardant enclosure** (`UL94 V-0`).
> - Triac phase-angle dimming (`CH1`) is for **PSC / shaded-pole / universal AC ceiling fans** and resistive lamps — **NOT** BLDC / inverter / remote-controlled smart fans.

---

## Key Functionality (Final Stackable `59.0 × 38.0 mm` Pair)

This repository documents the full hardware journey — from initial **KiCad/script concepts** to **fab-ready, `0 DRC Error` EasyEDA Standard PCBs** — culminating in a compact, **back-to-back (`B ↔ B`) stackable pair** that plugs together directly with **zero jumper wires**:

| Feature | Board | Hardware Implementation | Notes |
| :--- | :--- | :--- | :--- |
| **Wi-Fi + BLE / Matter Host** | `Host_ESP32C3_5V` | `ESP32-C3 SuperMini` (`U1`) | Native USB-C, onboard `3.3 V` LDO, Matter-over-Wi-Fi ready |
| **AC Ceiling Fan Speed Dimmer (`CH1`)** | `AC_Dimmer_2Ch` | `MOC3052M` (`600 V` random-phase) + `BTA08-600BW` (`8 A` snubberless) | Phase-angle timing synced to `100 Hz` zero-cross (`GPIO4`) |
| **Zero-Cross Detection (`ZVC`)** | `AC_Dimmer_2Ch` | `H11AA1M` (`5300 V RMS` bidirectional AC opto) | `100 Hz` pulse at `50 Hz` mains → `GPIO6` IRQ |
| **Silent AC Light Switch (`CH2`)** | `AC_Dimmer_2Ch` | `MOC3063M` (`600 V` zero-cross SSR) + `BTA08-600BW` | Zero click noise, zero contact arcing (`GPIO5`) |
| **Heavy-Duty Relay (`K1`)** | `Host_ESP32C3_5V` | `SRD-05VDC-SL-C` (`10 A / 250 V AC`) + `BC337-40` + `1N4007` | Dry-contact — switches AC lamps **or** `12 V DC` solenoid valves (`GPIO10`) |
| **Default-OFF Boot Safety** | Both | `10 kΩ` pull-downs on `RLY_CTL`, `DAT`, `DAT2` | All outputs stay **OFF** during boot, reset, or disconnect |
| **Temp & Humidity (`J_DHT`)** | `Host_ESP32C3_5V` | `1×3` header + `10 kΩ` pull-up (`+3V3`) | Ready for `DHT11` (`GPIO1`) |
| **Ambient Light Sensor (`J_LDR`)** | `Host_ESP32C3_5V` | `1×2` header + `10 kΩ` divider (`+3V3`) | Analog `0–3.3 V` input (`GPIO0 / ADC1_CH0`) |
| **Door / Window Reed Switch (`J_REED`)** | `Host_ESP32C3_5V` | Dedicated `1×2` header (`GPIO7`, `GND`) | Use internal `INPUT_PULLUP` |
| **Manual Switch / Jumper (`J_SW`)** | `Host_ESP32C3_5V` | Top-left corner `1×2` header (`GPIO3`, `GND`) | Easy edge-wire access |
| **Full Spare GPIO Breakout** | `Host_ESP32C3_5V` | `J_SPARE` (`1×4`) + `J_GPIO2` (`1×6`) | Every usable `ESP32-C3` pin exposed |

---

## Repository Structure

```text
Matter-Smart-Home-Controller-PCB/
├── Host_ESP32C3_5V_59x29/        # ★ FINAL Board A: ESP32-C3 + 5V Relay + Sensors + Gerber ZIP (59×38 mm)
├── AC_Dimmer_1Ch_47x27/          # ★ FINAL Board B: 2-Ch AC Fan Dimmer + Triac Switch + Gerber ZIP (59×38 mm)
├── 12vrelay_EasyEda/             # First ordered board: 5–12V DC 1-Relay DIY THT + Gerber ZIP (52×32 mm)
├── AC_Fan_2Light_Triac_Modular/  # Standalone relay-free 1× Fan + 2× Light SSR board (90×62 mm)
├── dc12v_1relay_boards/          # Early 12V 1-relay comparisons (ESP-01 vs ESP32-C3 & Ultra-Mini)
├── rev1_1_cost_opt/              # Early Rev 1.1 cost-optimized concept (98×75 mm)
├── rev2_0_mini/                  # Early Rev 2.0 mini SMD concept (65×45 mm)
├── docs/, kicad/, gerbers/, bom/, reports/, scripts/   # Rev 1.0 full concept (105×75 mm)
└── XDA_FORUM_POST.md             # Full maker story & write-up (BBCode version included)
```

---

## Step-by-Step Design Evolution & Images

### Step 1 — Initial Full Concept (`Rev 1.0`, `105 × 75 mm`)
Started with a splittable 3-module architecture (`HV Mains` → `8.0 mm reinforced isolation barrier + milled slots` → `SELV ESP32-C3-WROOM-02`), complete with relay, fan triac, zero-cross detector, USB-C, and expansion header.

| Rev 1.0 Circuit Schematic | Rev 1.0 2D PCB Layout (`105 × 75 mm`) |
| :---: | :---: |
| <img src="docs/schematic.svg" alt="Rev 1.0 Schematic" width="100%"> | <img src="docs/pcb_layout_2d.svg" alt="Rev 1.0 2D PCB Layout" width="100%"> |

*Full design & safety report: [docs/DESIGN_REPORT.md](docs/DESIGN_REPORT.md) · Interactive 3D preview: [docs/pcb_3d_preview.html](docs/pcb_3d_preview.html)*

---

### Step 2 — Cost-Optimization & Miniaturization (`Rev 1.1` → `Rev 2.0 Mini`)
To drop under the `< 100 × 100 mm` fab promo tier and fit behind a wall switch box, the board shrank from `105 × 75 mm` → **`98 × 75 mm`** (`Rev 1.1`) → **`65 × 45 mm`** (`Rev 2.0 Mini`).

| Rev 1.1 Cost-Optimized (`98 × 75 mm`) | Rev 2.0 Mini (`65 × 45 mm`) |
| :---: | :---: |
| <img src="rev1_1_cost_opt/docs/pcb_layout_2d_rev1_1.svg" alt="Rev 1.1 Cost Opt Layout" width="100%"> | <img src="rev2_0_mini/docs/pcb_layout_mini_rev2_0.svg" alt="Rev 2.0 Mini Layout" width="100%"> |

> **Key Lesson Learned:** Automated SMD assembly quotes for **5 prototype boards** came back at **₹4,500+ just in setup/stencil fees**. Switching to **100% Through-Hole (Zero SMD)** and **EasyEDA Standard** cut prototype cost dramatically and passed PCB fabrication review on the first try!

---

### Step 3 — First Real EasyEDA Order: `5–12 V DC` 1-Relay DIY (`52 × 32 mm`)
Built completely in **EasyEDA Standard** (`47` PTH holes, `0` SMD, `0` vias, **`DRC Errors: 0`**) using a plug-in `ESP32-C3 SuperMini`, `MP1584` buck module (way cooler than `AMS1117` at `12 V`!), `BC337-40` NPN (`800 mA`), `1N5822` + `1N4007`, and `SRD-05VDC-SL-C`.

| Schematic (`52 × 32 mm`) | Assembled Concept Render |
| :---: | :---: |
| <img src="12vrelay_EasyEda/SCHEMATIC_ESP32C3_DIY_5_12V_1Relay.svg" alt="12V 1-Relay Schematic" width="100%"> | <img src="12vrelay_EasyEda/FINAL_BOARD_PREVIEW.jpg" alt="12V 1-Relay Final Board Preview" width="100%"> |

*Files: [Gerber ZIP](12vrelay_EasyEda/) · [BOM CSV](12vrelay_EasyEda/BOM_ESP32C3_DIY_5_12V_1Relay.csv) · [Fab Specs](12vrelay_EasyEda/FAB_SPECIFICATIONS.txt) · [Assembly Guide](12vrelay_EasyEda/ASSEMBLY_AND_TEST_GUIDE.md) · [Purchase List](12vrelay_EasyEda/PURCHASE_LIST_ROBU_ROBOCRAZE.md)*

---

### Step 4 — Standalone Relay-Free `AC Fan + 2× Light` SSR Board (`90 × 62 mm`)
A dedicated **100% solid-state** mains board (`HLK-PM01` isolated `5 V`, `H11AA1M` zero-cross, `MOC3052M` random-phase fan dimmer, `2× MOC3063M` zero-cross light switches, `3× BTA08-600BW`, `J_CTRL` `1×8` SELV host header).

| Schematic (`90 × 62 mm`) | EasyEDA Verified PCB (`0 DRC`) | Real Component Concept Render |
| :---: | :---: | :---: |
| <img src="AC_Fan_2Light_Triac_Modular/SCHEMATIC_AC_Fan_2Light_Triac_Modular.svg" alt="90x62mm Schematic" width="100%"> | <img src="AC_Fan_2Light_Triac_Modular/EASYEDA_PCB_LAYOUT_VERIFIED.png" alt="90x62mm EasyEDA PCB" width="100%"> | <img src="AC_Fan_2Light_Triac_Modular/FINAL_BOARD_PREVIEW_90x62mm.jpg" alt="90x62mm Real Component Render" width="100%"> |

*Files: [Project Plan & Netlist](AC_Fan_2Light_Triac_Modular/PROJECT_PLAN_AND_NETLIST.md) · [BOM CSV](AC_Fan_2Light_Triac_Modular/BOM_AC_Fan_2Light_Triac_Modular.csv) · [Shopping List](AC_Fan_2Light_Triac_Modular/ROBU_SHOPPING_LIST.md)*

---

### Step 5 — Final Stackable `B ↔ B` Pair (`59.0 × 38.0 mm` × 2) ★

Both boards share the **exact same `59.0 × 38.0 mm` outline** and **identical `4× M3` (`Ø 3.2 mm` NPTH) corner holes** (`(3.5, 3.5)`, `(55.5, 3.5)`, `(3.5, 34.5)`, `(55.5, 34.5)`), so they stack **solder-side-to-solder-side (`B ↔ B`)** on `10–12 mm` nylon standoffs with a thin insulating sheet between them.

#### Board A: `Host_ESP32C3_5V_59x29` (`17` THT Parts · `63/63` Routed · **`DRC Errors: 0`**)

| 1. Initial Schematic | 2. With 5V Relay Added | 3. Added `DHT11`, `LDR` & `J_SW` |
| :---: | :---: | :---: |
| <img src="Host_ESP32C3_5V_59x29/EASYEDA_SCHEMATIC.png" alt="Host Initial Schematic" width="100%"> | <img src="Host_ESP32C3_5V_59x29/EASYEDA_SCHEMATIC_5V_RELAY.png" alt="Host 5V Relay Schematic" width="100%"> | <img src="Host_ESP32C3_5V_59x29/EASYEDA_PCB_59x38mm_FULL_FINAL.png" alt="Host Full Sensors PCB" width="100%"> |

| 4. `B ↔ B` Aligned + `J_REED` Added | 5. Final PCB (`J_SW` in Top-Left Corner) | 6. Concept Preview |
| :---: | :---: | :---: |
| <img src="Host_ESP32C3_5V_59x29/EASYEDA_PCB_59x38mm_REED_FINAL.png" alt="Host J_REED Final PCB" width="100%"> | <img src="Host_ESP32C3_5V_59x29/EASYEDA_PCB_59x38mm_SW_CORNER_FINAL.png" alt="Host Final Corner J_SW PCB" width="100%"> | <img src="Host_ESP32C3_5V_59x29/FINAL_BOARD_PREVIEW_59x29mm.jpg" alt="Host Real Component Concept" width="100%"> |

#### Board B: `AC_Dimmer_1Ch_47x27` → 2-Channel Upgrade (`19` THT Parts · `50/50` Routed · **`DRC Errors: 0`**)

| 1. Initial 1-Ch Schematic | 2. Added 4× `M3` Holes (`59×29 mm`) | 3. Matched `59×38 mm` + 2-Ch Upgrade |
| :---: | :---: | :---: |
| <img src="AC_Dimmer_1Ch_47x27/EASYEDA_SCHEMATIC.png" alt="Dimmer Schematic" width="100%"> | <img src="AC_Dimmer_1Ch_47x27/EASYEDA_PCB_LAYOUT_WITH_HOLES.png" alt="Dimmer with M3 Holes" width="100%"> | <img src="AC_Dimmer_1Ch_47x27/EASYEDA_PCB_59x38mm_2CH_FINAL.png" alt="Dimmer 2-Ch Final PCB" width="100%"> |

| 4. Final `B ↔ B` Mirror-Aligned PCB | 5. Exact EasyEDA 3D View | 6. Real Component Concept Render |
| :---: | :---: | :---: |
| <img src="AC_Dimmer_1Ch_47x27/EASYEDA_PCB_59x38mm_B2B_FINAL.png" alt="Dimmer B2B Final PCB" width="100%"> | <img src="AC_Dimmer_1Ch_47x27/EASYEDA_3D_EXACT_2CH.png" alt="Dimmer Exact EasyEDA 3D" width="100%"> | <img src="AC_Dimmer_1Ch_47x27/FINAL_BOARD_PREVIEW_2CH_BLUE.jpg" alt="Dimmer 2-Ch Blue Concept Render" width="100%"> |

---

## Exact `B ↔ B` Stacking & Interconnect Pinout (`0.00 mm` Error!)

```text
          Side A (Components UP)     <-- Host: ESP32-C3, 5V Relay, DHT11, LDR, J_SW, J_REED
    ================================     Host PCB  (59.0 x 38.0 mm)
          Side B (Solder DOWN)       |
             [10-12 mm Nylon         |   <-- Insulating sheet (Kapton / Mylar / FR-4)
              M3 Standoffs]          |       with cutout ONLY for 1x5 SELV header!
          Side B (Solder UP)         |
    ================================     Dimmer PCB (59.0 x 38.0 mm, FLIPPED)
          Side A (Components DOWN)   <-- Dimmer: U1-U3 Optos, Q1-Q2 Triacs, AC IN/OUT
```

When the Dimmer PCB is flipped around the Y-axis (`X_dimmer = 59.0 − X_host`, `Y_dimmer = Y_host`), **`Host J_BUS`** mates **1-to-1 straight through** with **`Dimmer J3`**:

| Pin | `Y` Pos | Host `J_BUS` (`X = 52.00 mm`) | Dimmer `J3` (`X = 7.00 mm`) | `X_host + X_dimmer` | Function |
| :---: | :---: | :--- | :--- | :---: | :--- |
| **1** | `13.92 mm` | `GND` | `GND` | **`59.00 mm`** | Common SELV ground |
| **2** | `16.46 mm` | `+5V` | `VCC` | **`59.00 mm`** | Regulated `5 V` supply |
| **3** | `19.00 mm` | `ZVC` (`GPIO6`) | `ZVC` | **`59.00 mm`** | `100 Hz` zero-cross pulse |
| **4** | `21.54 mm` | `DAT1` (`GPIO4`) | `DAT` (`CH1`) | **`59.00 mm`** | **CH1:** AC Ceiling Fan dimmer |
| **5** | `24.08 mm` | `DAT2` (`GPIO5`) | `DAT2` (`CH2`) | **`59.00 mm`** | **CH2:** Silent Zero-Cross Triac switch |

---

## Firmware Pinout Cheat Sheet (`ESP32-C3 SuperMini`)

| GPIO | Net | Connected To | Recommended Firmware Mode |
| :---: | :--- | :--- | :--- |
| `GPIO0` | `IO0` | `J_LDR` (`10 kΩ` divider) + `J_SPARE.1` | `ADC1_CH0` (analog light level) |
| `GPIO1` | `IO1` | `J_DHT` (`10 kΩ` pull-up) + `J_SPARE.2` | `DHT11` data |
| `GPIO3` | `IO3` | `J_SW` (top-left corner) + `J_GPIO2.2` | `INPUT_PULLUP` |
| `GPIO4` | `DAT1` | `J_BUS.4` → Dimmer **`CH1` (Fan/Dimmer)** | Output (phase-angle trigger pulse) |
| `GPIO5` | `DAT2` | `J_BUS.5` → Dimmer **`CH2` (Light Switch)** | Output (`HIGH` = ON, `LOW` = OFF) |
| `GPIO6` | `ZVC` | `J_BUS.3` ← Dimmer `U2` (`H11AA1M`) | Interrupt (`100 Hz` @ `50 Hz` mains) |
| `GPIO7` | `DAT3` | `J_REED` (top-right bay) + `J_SPARE.3` | `INPUT_PULLUP` (door/window reed) |
| `GPIO10` | `RLY_CTL` | Host **`K1` (`5 V 10 A` Relay)** | Output (`HIGH` = ON, `LOW` = OFF) |
| `GPIO2 / 8 / 9` | `J_GPIO2` | Spare breakout header | Strapping pins — avoid for always-LOW switches |
| `GPIO20 / 21` | `J_GPIO2` | UART0 `RX / TX` | Debug / flashing |

---

## Estimated Cost Breakdown (India, DIY Through-Hole)

| Item | Est. Cost |
| :--- | :---: |
| **Bare PCBs (5 pcs, 2-layer FR-4, 1.6 mm, 1 oz, HASL)** | **₹800 – ₹958** (+GST, e.g., LionCircuits) / **₹1,272 all-in** (INDiPCB) |
| **`AC_Dimmer_2Ch` Parts** (`U1–U3`, `Q1–Q2`, `R1–R11`, `J1–J3`) | **~₹190 – ₹240** / board |
| **`Host_ESP32C3_5V` Parts** (`ESP32-C3 SuperMini`, `K1`, `Q1`, `D1`, `R1–R4`, headers) | **~₹330 – ₹390** / board |
| **External Isolated `5 V` PSU** (`HLK-2M05` / `HLK-PM01` / bare flyback) | **~₹60 – ₹150** / unit |
| **Total Assembled Controller (1× Fan + 1× SSR Light + 1× 10A Relay + Sensors)** | **~₹580 – ₹780 / unit** (+ bare PCB share) |

---

## Assembly & Safety Checklist
1. Solder the **`1×5` `B ↔ B` header pointing out of Side B** on both boards.
2. Trim all THT leads short (`≤ 1.5 mm`) on Side B.
3. Stack using **`10–12 mm` *nylon* M3 standoffs** with a thin insulating sheet (`Kapton / Mylar / FR-4`) between Side B and Side B (cutout only for the `1×5` SELV header).
4. Add an upstream **fuse (`T2A`) + `MOV` (`10D431K`)** on `AC IN` and enclose inside a **UL94 V-0 plastic housing**.
5. **Never** connect non-isolated USB cables while `230 V AC` mains is live on the Dimmer side.

---

## License & Notes
Open hardware design shared for educational and DIY prototyping purposes. Verify clearances, load ratings, thermal dissipation, and local electrical safety/certification requirements before deploying any mains-connected device.

*Full maker story: [XDA_FORUM_POST.md](XDA_FORUM_POST.md)*
