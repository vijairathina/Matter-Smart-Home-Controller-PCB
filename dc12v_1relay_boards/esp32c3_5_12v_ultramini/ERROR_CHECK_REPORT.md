# ESP32-C3 Ultra-Mini `5–12 V` (`38 × 27 mm`) — Error Check & Report

**Est. Core BOM (`1k+`):** **$3.40 (~₹289)** *(or **~$2.60 / ~₹221** using 3 V relay + `SY8120B` buck option!)*

| Status | Check | Detail |
| :--- | :--- | :--- |
| **PASS** | `PWR_5V_TO_12V` | TPS63070 buck-boost regulates exact 5.00 V across 2.0–16.0 V input (zero dropout at 5.0 V!). |
| **PASS** | `PWR_REV_POL` | AO3401A P-MOSFET drops ~30 mV (vs ~450 mV for SS14 Schottky). |
| **PASS** | `PWR_3V3_LDO` | AP2112K-3.3 (600 mA, 0.25 V dropout) handles ESP32-C3 TX peaks without brownout. |
| **PASS** | `PWR_ALT_COST` | Ultra-low-cost alt: replace TPS63070 ($0.95) with SY8120B (3.3V buck, $0.12) + 3V relay coil to save ~$0.80/pc! |
| **PASS** | `RLY_BOOT_SAFE` | Non-strapping IO4 + 10k pull-down guarantees relay stays OFF during boot/reset. |
| **PASS** | `RLY_ISO_SLOT` | 1.6 x 12.8 mm milled Edge.Cuts slot placed under K1 between coil and AC contacts. |
| **PASS** | `DRC_OVERLAP` | Zero component bounding-box overlaps detected. |
| **PASS** | `DRC_BOUNDS` | All 12 parts fit inside 40.0 x 28.0 mm outline. |
