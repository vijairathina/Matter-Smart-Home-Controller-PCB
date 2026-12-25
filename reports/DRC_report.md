# DRC Report — ESP32-C3 Modular Matter Smart Home Controller (Rev 1.0)

**Generated:** 2026-12-21 15:37:13  
**Summary:** 8 PASS | 1 WARN | 0 FAIL

| Status | Code | Check | Detail |
| :--- | :--- | :--- | :--- |
| **PASS** | `DRC_TRACE_WIDTH` | Minimum trace width = 0.30 mm (rule >= 0.25 mm). |  |
| **PASS** | `DRC_HV_TRACE_WIDTH` | AC mains power traces range 1.00–3.00 mm (relay path = 3.00 mm, mains in/out = 2.50 mm). | IPC-2221 @ 20°C rise: 3.0 mm 1 oz handles ~5.1 A; 2 oz handles ~8.4 A. Specify 2 oz Cu for full 10 A load! |
| **PASS** | `DRC_MIN_DRILL` | Minimum drill = 0.30 mm (rule >= 0.30 mm). |  |
| **PASS** | `DRC_ANNULAR_RING` | Minimum via annular ring = 0.175 mm (rule >= 0.15 mm). |  |
| **PASS** | `DRC_ISO_BARRIER` | HV-to-SELV isolation barrier = 8.0 mm with 4 milled 2.0 mm Edge.Cuts slots. | Meets IEC 62368-1 / IEC 60664-1 reinforced insulation creepage target (>6.4 mm, PD2, 250VRMS). |
| **PASS** | `DRC_ANTENNA_KEEPOUT` | Zero copper pours and zero traces inside ESP32-C3 antenna keep-out zone (X=87..105, Y=5..25 mm). |  |
| **PASS** | `DRC_BOARD_BOUNDS` | All components positioned cleanly within 105.0 x 75.0 mm board outline. |  |
| **WARN** | `DRC_HLK_FOOTPRINT` | Verify HLK-5M05 through-hole pin pitch against supplied Hi-Link mechanical drawing (LCSC C209907) before fab release. |  |
| **PASS** | `DRC_SPLIT_ARCHITECTURE` | 3-module splittable panel (3 modules, 2 cut lines, 21 mouse-bite NPTH holes, 8 independent M3 holes). | Interconnect headers: JA1<->JA2 (HV AC), JB1<->JC1 (SELV 5V), JB2<->JC2 (SELV Ctrl). |
