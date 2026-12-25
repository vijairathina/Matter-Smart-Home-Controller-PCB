# `AC_Dimmer_1Ch_47x27` — Upgraded `XNB1874V2`-Compatible Module

**Size:** `47.0 × 27.0 mm` (2-layer FR-4, 1.6 mm, 1 oz Cu)  
**Compatible Pinout:** `J3`: `1: GND`, `2: DAT (DIM)`, `3: ZVC (Zero-Cross)`, `4: VCC (3.3–5 V)`  
**Safety Upgrade vs `XNB1874V2`:** Uses **`MOC3052M` (`600 V`)** instead of `MOC3021` (`400 V`), **`H11AA1M`** bidirectional zero-cross (eliminates extra bridge rectifier), and **`10 kΩ` default-OFF pull-down** on `DAT`.

> **Safety Note:** Like `XNB1874V2`, this compact `47 × 27 mm` dimmer has **no onboard fuse or MOV** — always add a fuse/MOV upstream on the `220–240 V AC` line and use a protective enclosure. For PSC/ceiling AC fans and resistive lamps only (not BLDC/inverter fans).
