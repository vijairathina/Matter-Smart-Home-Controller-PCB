# `AC_Fan_2Light_Triac_Modular` — Project Plan & Netlist

**Board Type:** Modular Relay-Free `1× AC Ceiling Fan + 2× AC Light (> 50 W)` Solid-State Power Board  
**Soldering:** **100% Through-Hole (Manual Soldering Iron — Zero SMD)**  
**Host Interface:** `J_CTRL` (`1×8` `2.54 mm` SELV header — plug in `ESP32-C3 SuperMini` or custom Matter-over-Wi-Fi host board later)  
**Target Isolation:** `8.0 mm` HV-to-SELV reinforced barrier + milled `2.0 mm` Edge.Cuts slots (IEC 62368-1)

---

## 1. Confirmed Requirements
- **`LT1` & `LT2` (> 50 W each):** Zero-cross SSR triac switches (`MOC3063M` + `BTA08-600BW`, `600 V / 8 A` snubberless, insulated tab).
- **`CH_FAN` (AC Ceiling Fan, PSC motor):** Phase-angle triac dimmer (`MOC3052M` random-phase `600 V` + `BTA08-600BW` + `H11AA1` zero-cross detector).
- **Default-OFF Safety:** `10 kΩ` pull-downs (`R6`, `R10`, `R14`) on all 3 triggers guarantee **all loads stay OFF** even with **no microcontroller plugged in**.

---

## 2. Exact Netlist

### Mains Input & Isolated 5 V PSU
- `J1.1 (AC_L_IN)` → `F1` (`T2A 250 V AC`) → **`AC_L_FUSED`**
- `J1.2 (AC_N)` → **`AC_N`**
- `RV1` (`MOV 275 V AC 10D431K`): across **`AC_L_FUSED`** ↔ **`AC_N`**
- `PS1` (`HLK-PM01`): `AC1`=`AC_L_FUSED`, `AC2`=`AC_N`, `+VO`=`+5V`, `-VO`=`GND`

### Zero-Cross Detector (`U1: H11AA1`)
- `AC_L_FUSED` → `R1 (33 kΩ 1 W)` → `U1.1`
- `AC_N` → `R2 (33 kΩ 1 W)` → `U1.2`
- `U1.4 (E)` → `GND`, `U1.5 (C)` → **`ZC_OUT`** (open-collector `100 Hz` pulse)

### Channel 1 — AC Ceiling Fan (`CH_FAN`)
- `J_CTRL.4 (FAN_TRIG)` → `R5 (180 Ω)` → `U2.1 (A)` · `U2.2 (K)` → `GND` · `R6 (10 kΩ)`: `FAN_TRIG` ↔ `GND`
- `Q1 (BTA08-600BW)`: `A1`=`AC_L_FUSED`, `A2`=`FAN_OUT`, `G`=`FAN_G`
- `U2 (MOC3052M)`: `Pin 6` → `R3 (360 Ω 1 W)` → `FAN_OUT` · `Pin 4` → `R4 (330 Ω 0.5 W)` → `FAN_G`

### Channel 2 — Light 1 (`CH_LT1`, Zero-Cross SSR)
- `J_CTRL.5 (LT1_TRIG)` → `R9 (180 Ω)` → `U3.1 (A)` · `U3.2 (K)` → `GND` · `R10 (10 kΩ)`: `LT1_TRIG` ↔ `GND`
- `Q2 (BTA08-600BW)`: `A1`=`AC_L_FUSED`, `A2`=`LT1_OUT`, `G`=`LT1_G`
- `U3 (MOC3063M)`: `Pin 6` → `R7 (360 Ω 1 W)` → `LT1_OUT` · `Pin 4` → `R8 (330 Ω 0.5 W)` → `LT1_G`

### Channel 3 — Light 2 (`CH_LT2`, Zero-Cross SSR)
- `J_CTRL.6 (LT2_TRIG)` → `R13 (180 Ω)` → `U4.1 (A)` · `U4.2 (K)` → `GND` · `R14 (10 kΩ)`: `LT2_TRIG` ↔ `GND`
- `Q3 (BTA08-600BW)`: `A1`=`AC_L_FUSED`, `A2`=`LT2_OUT`, `G`=`LT2_G`
- `U4 (MOC3063M)`: `Pin 6` → `R11 (360 Ω 1 W)` → `LT2_OUT` · `Pin 4` → `R12 (330 Ω 0.5 W)` → `LT2_G`

### Connectors
- **`J2` (`4P 5.08 mm` AC Load Out):** `1: FAN_OUT`, `2: LT1_OUT`, `3: LT2_OUT`, `4: AC_N`
- **`J_CTRL` (`1×8 2.54 mm` SELV Host):** `1: +5V`, `2: GND`, `3: ZC_OUT`, `4: FAN_TRIG`, `5: LT1_TRIG`, `6: LT2_TRIG`, `7: 3V3_OPT`, `8: SPARE`

---

## 3. Folder Contents
- `PROJECT_PLAN_AND_NETLIST.md` — this file
- `BOM_AC_Fan_2Light_Triac_Modular.csv` — complete THT component list
- *(Drop exported EasyEDA Gerber ZIP here once routing & DRC = 0 complete!)*
