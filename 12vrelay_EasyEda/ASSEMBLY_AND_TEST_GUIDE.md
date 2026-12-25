# Assembly & First Power-On Guide — `ESP32C3_DIY_5_12V_1Relay`

**Board:** `52.0 × 32.0 mm`, 2-Layer FR-4, `100% Through-Hole` (`47` PTH holes, `0` SMD, `0` vias)  
**Est. DIY Parts Cost:** **~₹377 / board** (`5 pcs` parts ≈ **₹1,885** + bare PCB ≈ **₹944** incl. GST → **~₹566 / working board**)

---

## 1. Manual Soldering Order (Shortest → Tallest)
1. **Resistors:** `R1` (`1 kΩ`), `R2` (`10 kΩ`) — no polarity.
2. **Diodes:**
   - `D1` (`1N5819`): **silver band** faces `U1` (`VIN_PROT`).
   - `D2` (`1N4007`): **silver band** faces `+3V3` (Pin 1, **opposite** `Q1` collector).
3. **Transistor:** `Q1` (`BC547B`, TO-92) — match flat face to silkscreen (`C / B / E`).
4. **Pin Headers:** `J3` (`1×6`), `U1` (`1×4` for Mini-360 buck module).
5. **Relay:** `K1` (`SRD-03VDC-SL-C`, `3 V` coil).
6. **Screw Terminals:** `J1` (`2P`, `5–12 V` in), `J2` (`3P`, `NO / COM / NC`).
7. **Last (use female headers if removable!):** `U3` (`ESP32-C3 SuperMini`).

---

## 2. CRITICAL First Power-On Check (Do Not Skip!)
1. **DO NOT plug in `U3` (`ESP32-C3 SuperMini`) yet.**
2. Solder `Mini-360` buck module onto `U1` (verify `IN+`, `IN-`, `OUT+`, `OUT-` match pins `1, 2, 3, 4`!).
3. Apply **`5–12 V DC`** to `J1` (`+` to Pin 1, `-` to Pin 2).
4. Measure between **`+3V3` and `GND`** with a multimeter and **turn the `Mini-360` brass pot until it reads exactly `3.30 V`**.
5. Disconnect power, plug in **`U3` (`ESP32-C3 SuperMini`)**, reconnect power, and verify:
   - Relay `K1` stays **OFF** during boot/reset (`R2 = 10 kΩ` pull-down on `IO4`).
   - `GPIO4` HIGH turns `K1` ON (audible click); `GPIO4` LOW turns `K1` OFF.

---

## 3. Files in This Folder Ready for Fab
- **Gerber ZIP (send directly to LionCircuits / INDiPCB / PCB team):** `Gerber_ESP32C3_DIY_5_12V_1Relay_PCB_ESP32C3_DIY_5_12V_1Relay_2026-12-21.zip`
- **Fab Spec Sheet (with exact CNC drill chart):** `FAB_SPECIFICATIONS.txt`
- **Bill of Materials (BOM, INR prices + MPNs):** `BOM_ESP32C3_DIY_5_12V_1Relay.csv`
