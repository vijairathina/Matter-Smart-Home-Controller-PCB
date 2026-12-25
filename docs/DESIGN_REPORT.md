# ESP32-C3 Modular Matter Smart Home Controller PCB — Engineering Design & Safety Report (Rev 1.0)

**Board:** `105.0 mm × 75.0 mm × 1.6 mm`, 2-Layer FR-4 (1 oz minimum; **2 oz outer copper recommended** for full 10 A relay / continuous fan loads)  
**Controller:** `ESP32-C3-WROOM-02-N4` (Wi-Fi 4 + BLE 5.0, Matter over Wi-Fi + BLE commissioning)  
**Mains Input:** `220–240 V AC, 50 Hz` (isolated via certified `HLK-5M05` AC-DC module)  
**Deliverables Status:** All 10 deliverables generated; **ERC: 8 PASS / 1 WARN / 0 FAIL**, **DRC: 7 PASS / 1 WARN / 0 FAIL**.

---

## 1. System Architecture & PCB Zone Layout

The PCB is strictly partitioned into three physical zones from left to right:

| Zone | X Range | Purpose | Key Rules |
| :--- | :--- | :--- | :--- |
| **HV Mains Zone** | `0.0 – 46.0 mm` | AC input (`J1`), fuse (`F1`), MOV (`RV1`), HLK-5M05 primary, relay AC contacts (`K1`), fan triac (`Q2`), snubber (`R18`/`C11`), zero-cross resistors (`R13`/`R14`), AC outputs (`J2`) | No SELV copper, no bare test points, wide power traces (`2.5–3.0 mm`). |
| **Reinforced Isolation Barrier** | `46.0 – 54.0 mm` (`8.0 mm`) | Physical gap + **4× milled `2.0 mm` Edge.Cuts slots** under `PS1`, `K1`, `U2`, and `U3` | Exceeds IEC 62368-1 / IEC 60664-1 reinforced creepage target (`> 6.4 mm`, PD2, `250 V RMS`). |
| **SELV Low-Voltage Zone** | `54.0 – 105.0 mm` | `5 V` filtering/protection (`F2`, `D1`, `C1`), `3.3 V` LDO (`U1`), `ESP32-C3-WROOM-02-N4` (`U4`), relay driver (`Q1`, `D4`), USB-C (`J3`), UART (`J4`), Expansion (`J5`), External Fan (`J6`), Test Points (`TP1–TP8`) | Solid GND pours on both layers outside RF keep-out. |
| **RF Antenna Keep-Out** | `X = 87..105 mm`, `Y = 5..25 mm` | ESP32-C3 onboard PCB antenna clearance | **Zero copper, zero planes, zero traces, zero components** on both layers. |

---

## 2. Verified ESP32-C3-WROOM-02-N4 GPIO Allocation

All assignments strictly use **exposed pins** on the 19-pin `ESP32-C3-WROOM-02-N4` (unexposed pins `IO0–IO3` are NOT used) and avoid all boot-strapping conflicts:

| Pin | GPIO | Net | Function | Strapping? | Boot / Reset State |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `3V3` | `3V3` | Regulated power (`3.0–3.6 V`) | — | Powered by `TLV1117-33IDCY` |
| 2 | `EN` | `EN` | Chip enable / reset | — | `10 kΩ` pull-up (`R1`) + `1 µF` (`C4`) + `SW1` |
| 3 | `IO4` | `RLY1_CTRL` | Light Relay 1 (`Q1` gate via `R10`) | No | **Default OFF** (`10 kΩ` pull-down `R11`) |
| 4 | `IO5` | `FAN_CTRL` | Fan Triac opto (`U2` via `R12`) | No | **Default OFF** (`10 kΩ` pull-down `R15`) |
| 5 | `IO6` | `ZC_IN` | Zero-cross input (`U3` `H11AA1`) | No | `10 kΩ` pull-up (`R19`) → `100 Hz` pulses @ `50 Hz` |
| 6 | `IO7` | `EXP_SDA_IO7` | Expansion `J5` / I²C SDA / `J6` Ext Fan | No | High-Z / I²C pull-up on daughterboard |
| 7 | `IO8` | `STATUS_LED` | Matter Status LED (`LED1`, active-LOW) | **Yes** | Pulled **HIGH** through `R2` (`1 kΩ`) + `LED1` |
| 8 | `IO9` | `BOOT_IO9` | Boot button `SW2` to GND | **Yes** | Internal pull-up (HIGH = normal SPI boot) |
| 10 | `IO10` | `EXP_SCL_IO10` | Expansion `J5` / I²C SCL | No | High-Z / I²C pull-up on daughterboard |
| 11 | `RXD` | `UART_RX` | UART0 RX (`J4`, `J5`) | No | Console / factory flashing (`3.3 V` only) |
| 12 | `TXD` | `UART_TX` | UART0 TX (`J4`, `J5`) | No | Console / factory flashing (`3.3 V` only) |
| 13 | `IO18` | `USB_DM` | Native USB D- (`J3` via `R20` `22 Ω`) | No | Built-in USB Serial/JTAG controller |
| 14 | `IO19` | `USB_DP` | Native USB D+ (`J3` via `R21` `22 Ω`) | No | Built-in USB Serial/JTAG controller |
| 9, 15, 19 | `GND` | `GND` | Ground & center thermal pad | — | Connected to SELV GND plane |

---

## 3. Power Supply & Thermal Margin Analysis

### 5 V Rail (`PS1`: Hi-Link `HLK-5M05`, `5 V / 1000 mA`, `5 W`, `3000 V AC` isolation)
| Load | Avg Current | Peak Current | Notes |
| :--- | :---: | :---: | :--- |
| `ESP32-C3-WROOM-02-N4` (Wi-Fi + BLE active) | `~110 mA` | `500 mA` | TX burst peak handled locally by `C1` (`470 µF`) + `C2` (`22 µF`) |
| `K1` Relay coil (`G5LE-1-DC5`, `63 Ω`) | `79.4 mA` | `79.4 mA` | Active only when light ON |
| `U2` `MOC3053M` opto LED (`R12 = 330 Ω`) | `~6.4 mA` | `~6.4 mA` | Exceeds `IFT(max) = 5 mA` |
| Status/Power LEDs + ZC pull-up | `~5 mA` | `~10 mA` | Low quiescent draw |
| **Total Onboard Load** | **`~201 mA`** | **`~596 mA`** | **~40% peak margin / ~80% avg margin** |
| **Available for Expansion (`J5`/`J6`)** | **`~400 mA`** | — | Suitable for 4× extra relay coils or sensor board |

### 3.3 V Rail (`U1`: TI `TLV1117-33IDCY`, `3.3 V / 800 mA` SOT-223)
- Dropout: `~1.2 V` (`5.0 V - 3.3 V = 1.7 V` headroom — meets regulation even with `D1` Schottky drop when `PS1` is `≥ 4.8 V`, though verify `D1` `Vf ≈ 0.35 V` @ `0.25 A`: `4.65 V - 3.3 V = 1.35 V` margin. *Recommendation: consider a lower-dropout regulator such as `TLV75533P` or `AP2112K-3.3` if running long-duration heavy Wi-Fi TX from USB OR-ing diode `D3`*).
- Average thermal dissipation: `(5.0 − 0.35 − 3.3) × 0.12 A ≈ 0.16 W` avg (`~0.68 W` peak burst) — well within SOT-223 copper-pour rating.

### Triac & Zero-Cross Thermal Dissipation
- **`Q2` (`BTA16-600BWRG`):** On-state voltage `Vt ≈ 1.2 V` → `~1.2 W per A RMS`. **Up to `1.0–1.5 A` (`230–345 W` fan):** PCB air cooling is sufficient. **Above `1.5 A`:** mount an insulated TO-220 heatsink inside a ventilated enclosure.
- **`R13` + `R14` (`2× 33 kΩ, 1 W`):** At `240 V AC`: `I_RMS = 240 / 66000 = 3.64 mA` → `P = 0.44 W` per resistor (`44%` of `1 W` rating).

---

## 4. IPC-2221 Trace Width Summary (`20 °C` temperature rise)

| Path | Routed Width | `1 oz (35 µm)` Capacity | `2 oz (70 µm)` Capacity | Recommendation |
| :--- | :---: | :---: | :---: | :--- |
| Relay AC (`AC_L_RELAY_IN`, `AC_L_LIGHT_OUT`) | `3.00 mm` | `~5.1 A` | `~8.4 A` | Specify **`2 oz Cu`** (or solder-tin HV bus) for `10 A` rated loads |
| Mains Input / Triac Output | `2.50 mm` | `~4.4 A` | `~7.3 A` | Sufficient for `≤ 2 A` fan + `PSU` |
| SELV `5 V` / `3.3 V` Rails | `0.80–1.20 mm` | `2.0–2.8 A` | `3.3–4.6 A` | Very low voltage drop |
| Control / USB / I²C Signals | `0.30–0.35 mm` | `> 1.0 A` | `> 1.6 A` | Good manufacturability margin |

---

## 5. Fan Motor Compatibility Matrix (`Q2` Triac vs `J6` External Controller)

| Fan Motor Type | Triac Phase-Angle (`Q2` + `MOC3053M`)? | Recommended Interface |
| :--- | :---: | :--- |
| **PSC (Permanent Split Capacitor) AC ceiling/exhaust fan** | **Yes** (may emit slight hum at very low speeds) | Onboard `J2` (`AC_L_FAN_OUT`) |
| **Shaded-Pole AC fan** | **Yes** | Onboard `J2` (`AC_L_FAN_OUT`) |
| **Universal (brushed) AC motor** | **Yes** | Onboard `J2` (`AC_L_FAN_OUT`) |
| **BLDC / DC Inverter ceiling fan** | **NO — DO NOT CONNECT** (risk of damage!) | External controller via **`J6`** (`5 V, PWM/I2C, GND`) |
| **Smart / RF-controlled fan with internal electronics** | **NO — DO NOT CONNECT** | On/Off relay or **`J6`** external controller |
| **3-phase / VFD AC fan** | **NO — DO NOT CONNECT** | External VFD via `0–10 V` / Modbus adapter on `J5` |

---

## 6. Modular Expansion Roadmap (4+ Relay Channels)

The `J5` (`2×6`, `2.54 mm`) expansion header provides `+5 V`, `+3.3 V`, `GND (×2)`, `I2C (IO7/IO10)`, `UART (TX/RX)`, `EN`, `BOOT`, `RLY1_CTRL`, and `FAN_CTRL`. To scale to **4, 8, or 16 relay channels** plus wall-switch inputs:
1. Mount a daughterboard on `J5` carrying an **`MCP23008` or `PCF8574`** I²C GPIO expander.
2. Replicate the verified `Q1 (2N7002) + R10 (100 Ω) + R11 (10 kΩ pull-down) + D4 (1N4148WS) + K1 (G5LE-1-DC5)` driver block per channel.
3. Add pull-up opto-isolated switch inputs on remaining expander pins for local physical toggle switches.

---

## 7. Flagged Open Items & Unresolved Safety Requirements

Before releasing this PCB for mass production or mains-connected deployment, the following items **must be resolved and verified**:

1. **FOOTPRINT CHECK (`DRC_HLK_FOOTPRINT`):** Cross-check the exact through-hole pin pitch and X/Y offsets of `PS1` (`HLK-5M05`) against the manufacturer mechanical drawing (or SnapEDA / EasyEDA `PWRM-TH_HLK-5M05`, LCSC `C209907`) before ordering bare boards.
2. **BRANCH OVERCURRENT PROTECTION:** `F1` (`T2A 250 VAC`) protects the PSU/control branch. If the `K1` relay switches a high-power lighting circuit (up to `10 A`), an external certified **MCB (B10 / B16)** must protect the lighting branch — do **not** route `10 A` through a `2 A` fuse.
3. **COPPER WEIGHT FOR `10 A` RELAY:** Specify **`2 oz (70 µm)` outer copper** if continuous load exceeds `~5 A`.
4. **USB-C SAFETY WARNING:** Never connect a grounded oscilloscope or non-isolated laptop charger to `J3` while probing the HV mains zone. Always use an isolated USB hub or differential HV probe during live mains debugging.
5. **ENCLOSURE & STRAIN RELIEF:** Final product requires a **UL94 V-0 flame-retardant enclosure**, proper cable strain relief, IP rating appropriate for installation, and dielectric withstand (`Hi-Pot`) production testing.
6. **REGULATORY CERTIFICATION:** This design follows IEC 62368-1 / IEC 60664-1 guidelines, but **formal safety (UL/CE/BIS/IEC), EMC (CISPR 32/FCC), RF (Wi-Fi/BLE), and CSA Matter certification** must be performed by an accredited test lab on the enclosed product.
7. **KICAD VISUAL CHECK:** Open `kicad/esp32c3_matter_controller.kicad_pcb` in KiCad 8 to run native `kicad-cli` DRC and visually confirm solder-mask/courtyard clearance before submitting `gerbers/` to your PCB fab.

---

## 8. Deliverable File Index

| Deliverable | Path |
| :--- | :--- |
| KiCad 8 Project | `kicad/esp32c3_matter_controller.kicad_pro`, `.kicad_sch`, `.kicad_pcb` |
| Gerber RS-274X Files (9 layers) | `gerbers/esp32c3_matter_controller-*.gbr` |
| Excellon NC Drill File | `gerbers/esp32c3_matter_controller.drl` |
| Bill of Materials (BOM) | `bom/BOM_ESP32C3_Matter_Controller.csv` |
| Pick-and-Place (CPL) | `bom/CPL_ESP32C3_Matter_Controller.csv` |
| ERC & DRC Reports | `reports/ERC_report.md` (`.json`), `reports/DRC_report.md` (`.json`) |
| Complete Circuit Schematic (SVG) | `docs/schematic.svg` |
| 2D PCB Layout (SVG) | `docs/pcb_layout_2d.svg` |
| Interactive 3D PCB Preview (HTML) | `docs/pcb_3d_preview.html` |
| Generator Source Scripts | `scripts/design_data.py`, `scripts/generate_all.py` |

---

## 9. Splittable 3-Module Panel Architecture

The PCB is designed to ship as a **single unified `105 × 75 mm` board** OR be **snapped apart along breakaway mouse-bite lines** (`0.5 mm` NPTH stamp holes, `21` perforations total) into **3 independent, mountable modules**:

| Module | Dimensions | Voltage Domain | Contents | Mounting Holes |
| :--- | :---: | :---: | :--- | :---: |
| **`MOD_PWR` (Module A)** | `48 × 31 mm` | HV + Isolated | `J1` AC In, `F1` Fuse, `RV1` MOV, `PS1` `HLK-5M05` | `MH1`, `MH2` (M3) |
| **`MOD_RLY` (Module B)** | `48 × 42 mm` | HV + Isolated | `K1` Relay, `J2` AC Out, `Q2` Triac, `U2` `MOC3053M`, `U3` `H11AA1`, Snubber | `MH3`, `MH4` (M3) |
| **`MOD_CTRL` (Module C)** | `55 × 75 mm` | **100% SELV** | `U1` `3.3 V` LDO, `U4` `ESP32-C3`, `Q1`, `D4`, `J3` USB-C, `J4` UART, `J5` Expansion, `J6` Ext Fan | `MH5`–`MH8` (M3) |

### Breakaway Cut Lines & Interconnect Headers
- **Vertical split (`X = 49.0 mm`, `Y = 0–75 mm`):** Separates the **100% SELV `MOD_CTRL`** from the mains side (`MOD_PWR` + `MOD_RLY`).
- **Horizontal split (`Y = 32.0 mm`, `X = 0–49 mm`):** Separates **`MOD_PWR`** from **`MOD_RLY`**.
- **Board-to-board links** (*DNP when kept unified; populate when snapped apart*):
  - **`JA1` ↔ `JA2`** (`2-pin 5.08 mm`, HV AC): `AC_L_FUSED`, `AC_N`
  - **`JB1` ↔ `JC1`** (`2-pin JST-XH`, SELV): `5V_RAW`, `GND`
  - **`JB2` ↔ `JC2`** (`5-pin JST-XH`, SELV): `5V`, `GND`, `RLY1_COIL_N`, `FAN_OPTO_A`, `ZC_IN`

