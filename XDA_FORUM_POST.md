# [DIY][Hardware] From Software Dev to Custom PCB Designer: How I Built a Modular ESP32-C3 Matter-over-Wi-Fi Smart Home Controller (Light + AC Ceiling Fan + Sensors)

**TL;DR:** I'm a software developer with zero formal PCB engineering background. Over a few intense evenings, I went from a blank screen to designing, iterating, getting rejected by a PCB fab, fixing my mistakes in **EasyEDA Standard**, and ordering real, manufacturable **2-layer Through-Hole PCBs** — a **59.0 × 38.0 mm stackable `B ↔ B` pair** supporting **Matter over Wi-Fi**, an **AC ceiling fan speed dimmer**, a **silent zero-cross AC Triac switch**, a **5V 10A relay**, plus **DHT11, LDR, reed switch, and jumper inputs**.

Here is the full story — every pivot, every mistake, the circuits, the BOM, the real fabrication costs, and every lesson learned so you can build your own too.

---

> **⚠️ IMPORTANT HIGH-VOLTAGE SAFETY DISCLAIMER**  
> This project interfaces with **220–240 V AC mains**, which can cause **fatal electric shock or fire**.
> - **Never** use non-isolated power supplies (e.g., `LNK304` or capacitive droppers) on boards with exposed pin headers or USB ports.
> - **Always** enclose mains-connected PCBs in a **non-conductive flame-retardant plastic enclosure** (UL94 V-0).
> - **Always** protect the AC mains line with an appropriately rated **fuse and MOV** upstream.
> - If you are not comfortable working with mains voltage, stick to the **5–12 V DC low-voltage relay board** or consult a qualified electrician.

---

## Chapter 1: The Goal — Why Build Instead of Buy?

As a software developer, I wanted a **modular, Matter-compatible smart home controller** that could:
1. Run **ESP32-C3** (Wi-Fi 4 + Bluetooth LE 5.0 commissioning — native **Matter over Wi-Fi** ready).
2. Switch **AC lights** and control the speed of a standard **AC ceiling fan** (PSC motor).
3. Stay **small enough** to hide behind a wall switch box.
4. Be **expandable** with extra GPIOs and sensors (temperature/humidity, ambient light, door/window reed switch, manual switch).
5. Be **affordable to prototype and easy to hand-solder** with a normal soldering iron.

And honestly? I wanted to prove to myself that a software developer can go all the way from **"I want to control a light and a fan"** to **uploading real Gerber files and receiving physical PCBs in the mail**.

---

## Chapter 2: Iteration Hell — How the Design Evolved

Hardware is a lot like software: your **v1.0** is almost always over-engineered, and your **real shipping version** is way simpler and smarter.

| Revision | Board Size | Key Idea | Why It Changed |
| :--- | :---: | :--- | :--- |
| **Rev 1.0 (Full)** | `105 × 75 mm` | `ESP32-C3-WROOM-02`, `HLK-5M05` (5W), Omron relay, `BTA16` triac, USB-C, splittable 3-module panel | Too big & pricey for first build; `105 mm` broke the `< 100×100 mm` fab promo tier |
| **Rev 1.1 (Cost-Opt)** | `98 × 75 mm` | `HLK-PM01` (3W), Hongfa relay, `BTA08`, SMD optos (`MOC3052SM`/`EL814S`), DNP optional headers | Better cost (`~$7.05` BOM), still large |
| **Rev 2.0 (Mini)** | `65 × 45 mm` | `ESP32-C3-MINI-1`, 6-pad pogo strip | 63% smaller — **but SMT machine assembly cost ₹4,500 for 5 boards!** |
| **12V 1-Relay (DIY THT)** | `52 × 32 mm` | **Zero SMD!** Plug-in `ESP32-C3 SuperMini` + buck module + 1× relay | **First real EasyEDA order!** `0 DRC Errors`, easy manual soldering |
| **AC Fan + 2× Light SSR** | `90 × 62 mm` | 100% relay-free solid-state (`HLK-PM01` + `H11AA1M` + `MOC3052M` + `2× MOC3063M`) | Great standalone board, wanted something even more compact & modular |
| **Final Stackable Pair (`B ↔ B`)** | **`59 × 38 mm` (×2)** | **Board 1:** Host (`ESP32-C3` + `5V` Relay + Sensors)<br>**Board 2:** 2-Ch AC (`Fan Dimmer` + `Triac Switch` + `ZCD`) | **Best of everything!** Exact same size, identical `4× M3` holes, direct plug-in `1×5` bus |

`[ATTACH IMAGE: docs/pcb_layout_2d.svg or docs/schematic.svg — Rev 1.0 Full Architecture]`

---

## Chapter 3: The Brutal Fab Rejection That Taught Me Everything

My first mistake was classic software-developer thinking: *"Why learn an EDA GUI when I can just write a Python script to generate RS-274X Gerber files?"*

The PCB manufacturer's engineering team politely hit me with reality:

> *"Dear Sir/Madam, we found errors on the attached Gerber and it is not manufacturable one!! Kindly use EasyEDA / KiCad / Eagle or Altium tools for PCB layout creations!!"*
>
> *"It looks like a painting!! Gerbers are a bit different! It should contain Copper Layer, Drill Charts, CNC drill information, Clear Size, Mount Hole Positions, Fab Layer and Fab Specifications!!"*

**Lesson #1:** Scripted geometry ≠ manufacturable PCB. Real EDA tools like **EasyEDA Standard** (runs right in the browser, zero install!) generate:
- Verified manufacturer/LCSC **footprints** with exact hole sizes and annular rings
- Netlist-linked **copper traces** and proper clearances
- Native **Design Rule Checks (DRC)**
- Real **CNC Excellon `.DRL` drill charts** and **Fab/Document layers (`.GDL`)**

Moving straight into **EasyEDA Standard** changed everything overnight. Every board after that passed with **`0 DRC Errors`**.

---

## Chapter 4: Board #1 Ordered — The `52 × 32 mm` DIY 1-Relay Board

Before tackling mains AC, I wanted a cheap, fast win to test ordering and hand-soldering.

- **Size:** `52.0 × 32.0 mm`, 2-layer, **100% Through-Hole (`47` PTH holes, `0` SMD, `0` vias)**
- **Parts:** `ESP32-C3 SuperMini` (`U3`), `MP1584` buck converter (`U1`), `SRD-05VDC-SL-C` relay (`K1`), `BC337-40` NPN transistor (`Q1`), `1N5822` Schottky (`D1`), `1N4007` flyback (`D2`), `1kΩ` (`R1`), `10kΩ` default-OFF pull-down (`R2`), `KF301` screw terminals (`J1`/`J2`), `1×6` spare GPIO header (`J3`).

`[ATTACH IMAGE: 12vrelay_EasyEda/FINAL_BOARD_PREVIEW.jpg — Assembled 52×32mm DIY 1-Relay Board]`

### The "Oops" Moments I Caught (So You Don't Have To)
1. **Never use `AMS1117 5V` at `12 V` input.** At `175 mA` (ESP32-C3 + relay coil), a linear regulator burns **~1.15 W** as heat (90–110 °C!). A switching **`MP1584` buck** wastes only **~0.10 W** and stays stone cold.
2. **Never use a PNP transistor (`BC557`) in an NPN spot (`Q1`).** And for a relay coil drawing `~120 mA`, **`BC337-40`** (`800 mA`, identical `C-B-E` pinout) is way better than `BC547B` (`100 mA` max).
3. **`3V` vs `5V` relay coils:** When `SRD-03VDC` went out of stock, I safely switched to a **`5V` relay** by trimming the `MP1584` to **exact `5.00 V`**, **leaving the ESP32-C3's `3V3` pin disconnected**, and jumping `5.00 V` straight to the SuperMini's **`5V` pin**.
4. **DRC = 0 ≠ Zero Physical Overlap!** EasyEDA only checks *copper* clearance — I spotted two tight spots (`Q1` and `R1` close to `K1`'s plastic housing) after rendering, which are easily solved by raising the resistor legs slightly during hand-soldering.

`[ATTACH IMAGE: 12vrelay_EasyEda/SCHEMATIC_ESP32C3_DIY_5_12V_1Relay.svg — 52×32mm DIY 1-Relay Schematic]`

---

## Chapter 5: The Main Event — Modular `B ↔ B` Stackable Pair (`59.0 × 38.0 mm`)

Once I saw how fast and clean **EasyEDA Standard** was, I returned to my original goal: **Matter-over-Wi-Fi control of an AC Ceiling Fan + AC Lights + Sensors**.

Instead of cramming everything onto one awkward oversized board, I designed **two identical `59.0 × 38.0 mm` PCBs** with **identical `4× M3` (`Ø 3.2 mm` NPTH) corner holes** (`(3.5, 3.5)`, `(55.5, 3.5)`, `(3.5, 34.5)`, `(55.5, 34.5)`) that stack **`B ↔ B` (solder-side-to-solder-side)** using **nylon M3 standoffs** and an insulating barrier sheet:

```text
          Side A (Components UP)     ◄── Host: ESP32-C3, 5V Relay, DHT11, LDR, J_SW, J_REED
    ════════════════════════════════     Host PCB  (59.0 × 38.0 mm)
          Side B (Solder DOWN)       │
             [10–12 mm Nylon         │   ◄── Insulating sheet (Kapton / Mylar / FR-4)
              M3 Standoffs]          │       with cutout ONLY for 1×5 SELV header!
          Side B (Solder UP)         │
    ════════════════════════════════     Dimmer PCB (59.0 × 38.0 mm, FLIPPED)
          Side A (Components DOWN)   ◄── Dimmer: U1–U3 Optos, Q1–Q2 Triacs, AC IN/OUT
```

### Exact Mirror Math (`1×5` Direct Plug-and-Play Bus — Zero Crossed Wires!)
When you flip the Dimmer PCB horizontally around the center (`X_dimmer = 59.0 − X_host`, `Y_dimmer = Y_host`), every pin lines up **1-to-1 straight through**:

| Pin | `Y` Position | Host `J_BUS` (`X = 52.00 mm`) | Dimmer `J3` (`X = 7.00 mm`) | `X_host + X_dimmer` | Function |
| :---: | :---: | :--- | :--- | :---: | :--- |
| **1** | `13.92 mm` | `GND` | `GND` | **`59.00 mm`** | Common SELV ground |
| **2** | `16.46 mm` | `+5V` | `VCC` | **`59.00 mm`** | Regulated 5 V supply |
| **3** | `19.00 mm` | `ZVC` (`GPIO6`) | `ZVC` | **`59.00 mm`** | 100 Hz zero-cross pulse |
| **4** | `21.54 mm` | `DAT1` (`GPIO4`) | `DAT` (`CH1`) | **`59.00 mm`** | **CH1:** AC Ceiling Fan dimmer |
| **5** | `24.08 mm` | `DAT2` (`GPIO5`) | `DAT2` (`CH2`) | **`59.00 mm`** | **CH2:** Silent Zero-Cross Triac switch |

---

### Board 1: `Host_ESP32C3_5V` (`59.0 × 38.0 mm` · 17 THT Parts · `0 DRC Errors`)

What started as a simple host board grew into a super-useful all-in-one smart-home brain:
- **MCU:** `ESP32-C3 SuperMini` (`U1`) — Wi-Fi 4 + BLE 5.0 (**Matter over Wi-Fi** ready!)
- **Clean 5V DC Input (`J1`):** Removed all AC parts from the host board so the controller side stays clean and safe.
- **Built-in `5V 10A` Relay (`K1` + `J2`):** Driven by `BC337-40` (`Q1`), `1N4007` flyback (`D1`), `1kΩ` (`R1`), and `10kΩ` default-OFF pull-down (`R2`) on **`GPIO10`**. *Bonus: a mechanical relay can switch `12V DC` solenoid valves too — something a triac can't do!*
- **Dedicated Sensor & Switch Ports (all `3.3V` safe!):**
  - **`J_DHT` (`1×3`):** DHT11 Temperature & Humidity (`+3V3`, `GPIO1`, `GND`) + `R3` (`10kΩ` pull-up)
  - **`J_LDR` (`1×2`):** LDR photoresistor (`+3V3`, `GPIO0 / ADC1_CH0`) + `R4` (`10kΩ` divider)
  - **`J_SW` (`1×2`, top-left corner):** Manual push-button / toggle jumper (`GPIO3`, `GND`)
  - **`J_REED` (`1×2`, top-right bay):** Magnetic door/window reed switch (`GPIO7`, `GND`)
- **All Spare GPIOs Broken Out:** `J_SPARE` (`1×4`) + `J_GPIO2` (`1×6`) — zero wasted pins!
- **Routing:** `63 / 63` connections (**`100.00%`**, `2` vias, **`DRC Errors: 0`**).

`[ATTACH IMAGE: Host_ESP32C3_5V_59x29/EASYEDA_PCB_59x38mm_SW_CORNER_FINAL.png — Host PCB Final EasyEDA Layout]`
`[ATTACH IMAGE: Host_ESP32C3_5V_59x29/FINAL_BOARD_PREVIEW_59x29mm.jpg — Host Real Component Concept Render]`

---

### Board 2: `AC_Dimmer_2Ch` (`59.0 × 38.0 mm` · 19 THT Parts · `0 DRC Errors`)

Inspired by compact commercial AC dimmer modules (like the `XNB1874V2`), **upgraded for Indian `220–240 V AC` mains** and expanded to **2 independent channels** in the exact same `59 × 38 mm` footprint:

- **Why I upgraded from `MOC3021` (`400 V`) → `MOC3052M` (`600 V`):**  
  `240 V AC + 10%` has a **peak of `373 V`** — a `400 V` optotriac leaves almost zero safety margin! **`600 V` optotriacs (`MOC3052M` / `MOC3063M`)** and **`BTA08-600BW` (`600 V / 8 A` snubberless insulated-tab triacs)** give over `220 V` of headroom.
- **`CH1` — AC Ceiling Fan Speed Dimmer:** `U1` (`MOC3052M` random-phase optotriac) + `Q1` (`BTA08-600BW`) synced to `U2` (`H11AA1M` bidirectional AC zero-cross detector, `5300 VRMS` isolation).
- **`CH2` — Silent Zero-Cross Triac Light Switch:** `U3` (`MOC3063M` zero-cross optotriac) + `Q2` (`BTA08-600BW`) — zero clicking, zero contact arcing!
- **Default-OFF Safety:** `10kΩ` pull-downs (`R6`, `R11`) keep **both AC channels OFF** during boot, reset, or when disconnected.
- **Unbroken Center Isolation Column:** `U1`, `U2`, and `U3` sit straight down the middle (`SELV LEFT`, `HV RIGHT`, `7.62 mm` DIP-6 barrier).
- **Routing:** `50 / 50` connections (**`100.00%`**, `1` via, **`DRC Errors: 0`**).

`[ATTACH IMAGE: AC_Dimmer_1Ch_47x27/EASYEDA_PCB_59x38mm_B2B_FINAL.png — 2-Ch Dimmer Final B↔B EasyEDA Layout]`
`[ATTACH IMAGE: AC_Dimmer_1Ch_47x27/EASYEDA_3D_EXACT_2CH.png — Exact EasyEDA 3D Assembled View]`

> **Fan Compatibility Note:** Triac phase-angle dimming (`CH1`) works with **PSC / shaded-pole / universal AC ceiling fans** and resistive lamps — **NOT** BLDC / inverter / RF-remote fans!

---

## Chapter 6: Why I Chose External Isolated `5V` PSU Over `LNK304`

I briefly looked at a popular blog schematic using **`LNK304`** for a tiny transformerless `220 V AC → 5 V DC` supply.

**Hard nope.** A transformerless `LNK304` buck is **non-isolated** — its `5 V` and `GND` rails sit directly at **lethal mains voltage**. Touching a sensor pin or plugging in a USB-C cable could electrocute you or fry your laptop.

For powering the `Host` board safely, always use a **transformer-isolated `220 V → 5 V` module** (e.g., `HLK-PM01`, `HLK-2M05`, or a compact insulated `5 V 700 mA` flyback SMPS) with an upstream **fuse + `275 V AC` MOV**.

---

## Chapter 7: Real Fabrication & Cost Breakdown (India)

Live instant quotes checked for **5 bare PCBs** (`2-layer FR-4, 1.6 mm, 1 oz Cu, Green HASL`):

| Manufacturer | 5 pcs Bare PCB | Shipping & Tax | Lead Time | Notes |
| :--- | :--- | :--- | :---: | :--- |
| **LionCircuits** | **₹800** (`40×28 mm`) / **₹958** (`65×45 mm`) | +18% GST + domestic courier | **4–5 WD** | Fastest & lowest landed cost in India |
| **INDiPCB** | **₹999** *(3 pcs: ₹699)* | **₹1,272 all-in** (incl. ₹79 ship + 18% GST) | 6 WD | Needs `≥ 0.5 mm` drill / `≥ 0.25 mm` trace on Offer tier |
| **PCB Power Market** | **₹3,490** (`65×45 mm`) | **₹4,118 all-in** (free freight + GST) | 7 WD | ISO/UL industrial grade, free e-test |
| **JLCPCB** | `$2.10` (`40×28 mm`) | +`$9.50` UPS + **customs/IGST/KYC extra** | 7–10+ WD | Cheap sticker price, customs hassle for 5 pcs |

### The Biggest Cost Surprise: Machine Assembly vs DIY
- **Automated SMT Assembly (5 pcs) in India:** **₹4,500+** just for machine setup + stencil (**₹900/board**!).
- **My solution:** Convert everything to **100% Through-Hole (Zero SMD)**, order **bare PCBs only (~₹800–₹958)**, buy parts locally, and **hand-solder in 15 minutes**!

| Stackable Module | Est. DIY Parts (India) |
| :--- | :---: |
| **`AC_Dimmer_2Ch`** (`U1–U3`, `Q1–Q2`, `R1–R11`, `J1–J3`) | **~₹190 – ₹240** |
| **`Host_ESP32C3_5V`** (`ESP32-C3 SuperMini`, `K1`, `Q1`, `D1`, `R1–R4`, headers) | **~₹330 – ₹390** |
| **External Isolated `5V` PSU** (`HLK-2M05` / `HLK-PM01` / bare flyback) | **~₹60 – ₹150** |
| **Total Smart Home Controller (1× Fan + 1× SSR Light + 1× 10A Relay + DHT11 + LDR + Reed)** | **~₹580 – ₹780 / unit** *(plus bare PCB share!)* |

---

## Chapter 8: What I Learned (Tips for Fellow Software Devs)

1. **Skip scripting Gerbers — go straight to EasyEDA Standard or KiCad.** You'll save days and your fab will actually accept the ZIP.
2. **Treat `DRC = 0` like a compiler pass, not a QA pass.** It catches copper shorts, *not* two plastic boxes colliding or a hole too small for a `1N5822`'s thick `1.2 mm` leads.
3. **Never compromise on mains isolation.** Spend the extra ₹60–₹150 for an isolated `5 V` SMPS and `600 V` optotriacs.
4. **Always add `10 kΩ` pull-downs on relay/triac GPIOs.** Every output stays safely **OFF** during boot, reset, flashing, or MCU disconnect.
5. **Avoid strapping pins (`GPIO2 / GPIO8 / GPIO9` on ESP32-C3)** for relays, triacs, or reed switches.
6. **Stacking two `59 × 38 mm` boards `B ↔ B`** is surprisingly awesome — modular, easy to debug, and easy to swap the MCU later (e.g., `ESP32-C6` for **Matter over Thread**!).

---

## Quick Pinout Cheat Sheet (Firmware Ready!)

| ESP32-C3 Pin | Net | Connected To | Firmware Mode |
| :---: | :--- | :--- | :--- |
| `GPIO0` | `IO0` | `J_LDR` (`10kΩ` divider) + `J_SPARE.1` | `ADC1_CH0` (analog input) |
| `GPIO1` | `IO1` | `J_DHT` (`10kΩ` pull-up) + `J_SPARE.2` | `DHT11` data |
| `GPIO3` | `IO3` | `J_SW` (top-left corner) + `J_GPIO2.2` | `INPUT_PULLUP` |
| `GPIO4` | `DAT1` | `J_BUS.4` → Dimmer **`CH1` (Fan/Dimmer)** | Output (phase-angle pulse) |
| `GPIO5` | `DAT2` | `J_BUS.5` → Dimmer **`CH2` (Light Switch)** | Output (`HIGH` = ON, `LOW` = OFF) |
| `GPIO6` | `ZVC` | `J_BUS.3` ← Dimmer `U2` (`H11AA1M`) | Interrupt (`100 Hz` @ `50 Hz`) |
| `GPIO7` | `DAT3` | `J_REED` (top-right bay) + `J_SPARE.3` | `INPUT_PULLUP` |
| `GPIO10` | `RLY_CTL` | Host **`K1` (`5V 10A` Relay)** | Output (`HIGH` = ON, `LOW` = OFF) |

---

## Next Steps
- Flash **ESPHome / Matter SDK (ESP-Matter)** firmware with BLE commissioning, phase-angle ceiling fan timer ISR, DHT11/LDR telemetry, and reed-switch door/window automation.
- Add **3D-printed flame-retardant enclosure** with vents and proper cable strain relief.
- Maybe build a **`ESP32-C6` Thread/Matter** drop-in host board later!

---

*Built with curiosity, EasyEDA Standard, a soldering iron, and way too many DRC checks. Happy to answer any questions if another dev wants to try their first PCB!*
