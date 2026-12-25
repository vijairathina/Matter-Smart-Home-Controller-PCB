# `Host_ESP32C3_5V_59x29` — Plug-and-Play Matter Host + Isolated 5 V PSU

**Matching Size:** **`59.0 × 29.0 mm`** with **identical `4× M3` corner holes** `(3.5, 3.5), (55.5, 3.5), (3.5, 25.5), (55.5, 25.5)` — stacks directly on brass standoffs with **`AC_Dimmer_1Ch_47x27`**!  
**Soldering:** **100% Through-Hole (7 parts total — ZERO SMD!)**

## Low-Cost Safe Power Supply (`PS1`)
- Uses a **4-pin header** wired to **any low-cost transformer-isolated `220 V AC → 5 V DC` module** (₹45–₹80 bare flyback SMPS `5 V / 700 mA`, `HLK-2M05`, or `HLK-PM01`) — **NOT `LNK304`** (non-isolated shock hazard avoided!).
- Protected by **`F1` (`T2A 250 V AC`)** + **`RV1` (`10D431K` MOV)**.

## Plug-and-Play Parallel Bus (`J_BUS`, `1×6 2.54 mm`)
| Pin | Net | Connects To | ESP32-C3 GPIO |
| :---: | :--- | :--- | :--- |
| 1 | `GND` | Shared (`J3.1` on all dimmers) | `GND` |
| 2 | `+5V` | Shared (`J3.4` on all dimmers) | `5V` (onboard 3.3V LDO!) |
| 3 | `ZVC` | **1st dimmer `J3.3` only** | `IO6` (IRQ input) |
| 4 | `DAT1` | Fan dimmer `J3.2` | `IO4` (non-strapping) |
| 5 | `DAT2` | Light 1 dimmer `J3.2` | `IO5` (non-strapping) |
| 6 | `DAT3` | Light 2 dimmer `J3.2` | `IO7` (non-strapping) |

*Note: `J_SPARE` (`1×4`) breaks out `IO0`, `IO1`, `IO10`, and `GND` for wall switches or future sensors.*
