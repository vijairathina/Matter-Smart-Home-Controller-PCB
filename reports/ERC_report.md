# ERC Report — ESP32-C3 Modular Matter Smart Home Controller (Rev 1.0)

**Generated:** 2026-12-21 15:37:13  
**Summary:** 8 PASS | 1 WARN | 0 FAIL

| Status | Code | Check | Detail |
| :--- | :--- | :--- | :--- |
| **PASS** | `ERC_NET_CONN` | All 39 electrical nets have >= 2 connected pins. |  |
| **PASS** | `ERC_STRAP_IO8` | GPIO8 strapping pin safe (active-LOW status LED pulled HIGH to 3.3V via R2). | Pin 7 net = STATUS_LED |
| **PASS** | `ERC_STRAP_IO9` | GPIO9 strapping pin safe (internal pull-up, SW2 BOOT button only to GND). | Pin 8 net = BOOT_IO9 |
| **PASS** | `ERC_ACTUATOR_PINS` | Relay1 (IO4) and Fan Triac (IO5) use non-strapping GPIOs with 10k pull-downs (R11, R15) for default-OFF boot state. | IO4=RLY1_CTRL, IO5=FAN_CTRL |
| **PASS** | `ERC_PWR_5V` | HLK-5M05 (5V / 1000 mA) provides ~40% peak headroom and ~75% continuous headroom. | Est avg: 250 mA (1.25 W); Est peak w/ TX+relay: 595 mA (2.98 W); Expansion budget: ~400 mA. |
| **PASS** | `ERC_PWR_3V3` | TLV1117-33IDCY (3.3V / 800 mA) safely supplies ESP32-C3 (500 mA peak TX) + logic (~20 mA). | Thermal dissipation avg ~0.41 W @ 240 mA; ensure generous copper pour on tab pin 4. |
| **PASS** | `ERC_ISOLATED_PSU` | Isolated AC-DC module HLK-5M05 (3000 VAC) used — NO non-isolated capacitive/buck dropper. | All control paths cross barrier via optocouplers (MOC3053M 4170VAC, H11AA1 5300VRMS) or relay coil (G5LE-1). |
| **PASS** | `ERC_TRIAC_VDRM` | MOC3053M (600V VDRM) and BTA16-600BWRG (600V VDRM) provide >220V margin above 240VAC+10% peak (373V). | Superior to 400V MOC3021/MOC3023 for 220-240VAC mains. |
| **WARN** | `ERC_FAN_COMPAT` | Triac phase-angle control is ONLY compatible with PSC/shaded-pole/universal AC fan motors — NOT BLDC/inverter/smart fans. | External controller header J6 provided for BLDC/PWM fans. |
