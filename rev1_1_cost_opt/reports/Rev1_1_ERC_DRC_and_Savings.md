# Cost-Optimized Rev 1.1 Verification & Savings Report

**Generated:** 2026-12-21 16:00:50  
**Board Size:** `98.0 × 75.0 × 1.6 mm` (fits `< 100 × 100 mm` promo tier!)  
**Est. Core BOM (unified, DNP skipped, 100+ qty ref):** **$7.05** (~₹599)

## ERC / DRC Checks
| Status | Code | Result |
| :--- | :--- | :--- |
| **PASS** | `DRC_PROMO_SIZE` | Board size 98.0 x 75.0 mm fits inside 100 x 100 mm fab promo tier (-7 mm vs Rev 1.0). |
| **PASS** | `DRC_ISO_BARRIER` | 8.0 mm reinforced isolation barrier preserved with 4 milled 2.0 mm slots. |
| **PASS** | `DRC_ANTENNA_KEEPOUT` | Zero copper inside 18 x 20 mm ESP32-C3 antenna keep-out (X=80..98, Y=5..25 mm). |
| **PASS** | `ERC_MOC3052_DRIVE` | R12 = 180 Ohm gives ~11.7 mA LED current @ 3.3V (safely exceeds MOC3052SM IFT <= 10 mA). |
| **PASS** | `ERC_TRIAC_600V` | BTA08-600BW & MOC3052SM retain full 600V VDRM margin for 220-240VAC mains. |
| **PASS** | `DRC_SPLIT_ARCH` | 3-module splittable panel preserved (MOD_PWR 45x31, MOD_RLY 45x42, MOD_CTRL 51x75, 8x M3 holes). |
| **WARN** | `ERC_HLK_PM01_MARGIN` | HLK-PM01 (3W / 600mA) covers onboard load (~596mA peak, ~200mA avg). Use HLK-5M05 if adding 4+ expansion relays. |
| **WARN** | `DRC_HLK_FOOTPRINT` | Verify HLK-PM01 exact pin pitch against Hi-Link datasheet before fab release. |

## Rev 1.0 vs Rev 1.1 Comparison
| Parameter | Rev 1.0 (Full) | Rev 1.1 (Cost-Opt) | Benefit |
| :--- | :--- | :--- | :--- |
| Board Size | `105 × 75 mm` | **`98 × 75 mm`** | Under `100×100 mm` promo tier |
| Copper Weight | `2 oz` rec. (10 A) | **`1 oz`** (≤ 5 A lighting) | Saves ~$0.50–$1.00/pc |
| Isolated PSU | `HLK-5M05` (5 W) | **`HLK-PM01`** (3 W) | Saves ~$0.60–$1.10/pc |
| Relay `K1` | Omron `G5LE-1-DC5` | **Hongfa `HF3FF/005-1ZS`** | Saves ~$0.45–$0.85/pc |
| Triac `Q2` | `BTA16-600BWRG` (16 A) | **`BTA08-600BW`** (8 A) | Saves ~$0.25–$0.45/pc |
| Optos `U2`/`U3` | THT `MOC3053M`/`H11AA1` | **SMD `MOC3052SM`/`EL814S`** | Cuts THT hand-soldering |
| LDO `U1` | `TLV1117-33IDCY` | **`AMS1117-3.3`** | LCSC Basic (no feeder fee) |
| USB-C / Snubber / Split links | Populated | **Footprint kept, DNP/OPT** | Saves ~$1.60–$2.50/pc |
| Safety (ISO, Fuse, MOV, 600V) | Full | **Full (unchanged)** | Zero safety compromise |
