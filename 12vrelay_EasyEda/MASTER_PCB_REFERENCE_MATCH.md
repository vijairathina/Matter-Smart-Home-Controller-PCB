# Master PCB Reference Match — `ESP32C3_DIY_5_12V_1Relay` (`52 × 32 mm`)

**Gerber Archive:** `Gerber_ESP32C3_DIY_5_12V_1Relay_PCB_ESP32C3_DIY_5_12V_1Relay_2026-12-21.zip`  
**Orders Matched:** **Robu.in (`₹561.07` incl. GST)** + **Robocraze (`₹1,542`)**  
**Mode:** **`5 V` Relay Mod** (`MP1584` set to **`5.00 V`**, input **`6.5–12 V DC`**)

---

## 1. Master Reference Match (`11` PCB Parts)

| PCB Ref | Design Requirement | Purchased Item | Store (Order S.No) | Qty Bought | Status | Soldering / Orientation Note |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- |
| **`J1`** | `KF301-2P` (`5.0 mm`) | `KF301 2-Pin Screw Terminal Connector` | Robu (#7) | 4 | **OK** | Exact match (`1: +6.5–12V IN`, `2: GND`) |
| **`D1`** | `1N5819` (`DO-41`) | `1N5822 Schottky Diode` | Robu (#4) | 2 | **OK (stub leads)** | Leads `~1.2 mm` > `1.0 mm` hole — solder using thin resistor-leg stubs. **Silver band faces LEFT.** |
| **`D2`** | `1N4007` (`DO-41`) | `1N4007 Through-Hole Diode` | Robu (#6) | 9 | **OK** | Exact match (relay flyback). **Silver band faces LEFT.** |
| **`Q1`** | `BC547B` / `BC337` **NPN** | **`BC337-40 NPN Transistor`** | Robu (#9) | 4 | **BEST MATCH** | `800 mA` rating, identical `C-B-E` pinout! Tilt slightly away from `K1` housing. **DO NOT use Robocraze #5 (`BC557 PNP`)!** |
| **`R1`** | `1 kΩ` ¼W axial | `1kΩ Resistor (Pack of 10)` | Robocraze (#1) | 10 | **OK** | Mount slightly raised (~2–3 mm) or vertical to clear `K1` corner |
| **`R2`** | `10 kΩ` ¼W axial | `10kΩ Resistor (Pack of 10)` | Robocraze (#2) | 10 | **OK** | Default-OFF pull-down (`IO4 → GND`) |
| **`U1`** | `Mini-360` buck (4P hdr) | `MP1584 DC-DC Step-Down Converter` | Robocraze (#4) | 2 | **OK** | Wire `IN+ / IN- / OUT+ / OUT-` to `U1` pins `1 / 2 / 3 / 4` using 4 short wires. **Trim `OUT+` = `5.00 V` first!** |
| **`K1`** | `SRD-03VDC` (`3 V` coil) | `5V 10A PCB Mount Sugar Cube Relay` | Robocraze (#3) | 2 | **OK (5 V mod)** | Use the 3-step `5 V` mod below (no `3 V` relay needed!). |
| **`U3`** | **`ESP32-C3 SuperMini`** | — | — | 0 | **MISSING** | **Must buy!** (`1×` per PCB) |
| **`J2`** | **`KF301-3P`** (`5.0 mm`) | — | — | 0 | **MISSING** | **Must buy!** (`1: NO`, `2: COM`, `3: NC`) |
| **`J3`** | **`1×6` male pin header** | — | — | 0 | **MISSING (opt.)** | Break from a `1×40` `2.54 mm` male Berg strip |

---

## 2. CRITICAL — 3-Step `5 V` Relay Safe Wiring Mod

Because `SRD-03VDC` (`3 V` coil) is out of stock, run the board safely using your **`5V 10A` relay**:

1. **Set `MP1584` (`U1`) to exact `5.00 V`:** Power `J1` with `6.5–12 V DC`, measure `OUT+` to `GND` with a multimeter, and turn the pot to **`5.00 V`** *before* attaching `U3`.
2. **Do NOT solder `U3`'s `3V3` pin:** Snip or bend out the `3V3` pin on the `ESP32-C3 SuperMini` so `5 V` **never** enters the `3V3` pin *(5 V on `3V3` burns the chip!)*.
3. **Add 1 jumper wire:** Solder one short wire from **`U1` Pin 3 (`OUT+` = `5.00 V`)** directly to **`U3`'s `5V` pin** *(double-check the physical `5V` & `3V3` labels printed on your board!)*.

---

## 3. Do NOT Mount on This PCB (Other Project Items)
- **Robu.in:** Heat shrink (#1), `RCWL-0516` radar (#2), `NodeMCU ESP8266` (#3), free `0603`/`0402` SMD resistors (#5, #8, #10), `ESP-01S` relay module (#11)
- **Robocraze:** **`BC557 PNP` (#5 — WRONG polarity for `Q1`!)**, chargers/batteries/holders (#6, #7, #9, #10, #12), `AMS1117` modules (#8, #11), `VL53LDK` (#13), IR receivers (#14, #15), soil sensors (#16), 1-ch relay modules (#17), **`12V` solenoid valves (#18 — can be switched by `J2`!)**

---

## 4. Remaining Items to Buy (Only 2 Essential!)
1. **`ESP32-C3 SuperMini`** (`U3`) — ×1 per board
2. **`KF301-3P`** (`J2`, `5.0 mm` pitch) — ×1 per board
3. *(Optional)* `1×40` `2.54 mm` male Berg strip (for `J3`) + `2× 1×8` female headers (makes `U3` removable)

---

## 5. Related Files in This Folder
- **Gerber ZIP:** `Gerber_ESP32C3_DIY_5_12V_1Relay_PCB_ESP32C3_DIY_5_12V_1Relay_2026-12-21.zip`
- **BOM CSV:** `BOM_ESP32C3_DIY_5_12V_1Relay.csv`
- **Fab Spec Sheet:** `FAB_SPECIFICATIONS.txt`
- **Schematic SVG:** `SCHEMATIC_ESP32C3_DIY_5_12V_1Relay.svg`
- **Assembly & Test Guide:** `ASSEMBLY_AND_TEST_GUIDE.md`
