# 12V DC Input, 1× 5V Relay Mini Boards — ESP-01 vs ESP32-C3 Comparison

**Generated:** 2026-12-21 16:37:45

## Size & Cost Comparison
| Metric | **ESP-01 (`ESP8266`)** | **ESP32-C3-MINI-1 (`Matter`)** | **Difference** |
| :--- | :---: | :---: | :---: |
| **Board Size** | `42 × 28 mm` (`1,176 mm²`) | `42 × 32 mm` (`1,344 mm²`) | `+4 mm` height (`+14%` area) |
| **BOM (5 pcs)** | `$4.23` (~₹360) | `$4.70` (~₹400) | `+$0.47` (+₹40) |
| **BOM (100 pcs)** | `$2.81` (~₹239) | `$3.22` (~₹274) | `+$0.41` (+₹35) |
| **BOM (1,000+ pcs)** | `$2.12` (~₹180) | `$2.60` (~₹221) | `+$0.48` (+₹41) |
| **Bare PCB (`1k+`, panelized)** | ~₹12–₹18 / pc | ~₹14–₹20 / pc | +₹2 / pc |
| **Total Assembled (`1k+`)** | **~₹220–₹260 / pc** | **~₹265–₹310 / pc** | **~+₹45–₹50 / pc** |
| **Wi-Fi / BLE / Matter** | Wi-Fi only (NO BLE, **NO Matter**) | **Wi-Fi 4 + BLE 5.0 + Matter** | Huge feature win |
| **Spare GPIOs Broken Out** | 3 pins (`IO0, TX, RX`) | **8+ pins (`IO0/1/5/6/7/10/TX/RX`)** | Much easier expansion |
| **Relay Boot Safety** | Active-LOW on `IO2` (strapping pin!) | **Non-strapping `IO4` + `10k` PD** | Cleaner & safer |
