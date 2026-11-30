# Whoop board (phase 5): design notes

The on-quad DVR for **65 mm and 75 mm whoops**, where weight comes first. Same recorder and the same RV1103 + TP9950 circuit as the other stage 2 products, cut down to what a whoop needs.

Status: **concept, 2026-11-30.** No schematic yet. The weights below are estimates, not measurements. This board comes after the full-size board ([roadmap phase 5](../ROADMAP.md#phase-5-integrated-on-quad-boards)).

## Decisions (2026-11-30)

| Topic | Decision | Why |
|---|---|---|
| Features | **Video + audio recorder.** IMU footprint on the board, fitted as an option | The IMU adds about 0.02 g and a 2.5 x 3 mm footprint, so Gyroflow stays possible at almost no cost. No WiFi on the board |
| Storage for recordings | **microSD in a hinged (flip-lid) socket: Molex 47219-2001**, the same part as the full-size board, soldered by hand | NAND prices and stock are bad and getting worse (see [Supply](#supply-2026-11)). The pilot buys the card, so storage isn't on our BOM. A hinged lid holds the card better in crashes than push-push. One socket part for both boards: one footprint, one part to stock. Hand-soldering it means JLC only assembles one side |
| Storage for the OS | **Small SPI flash** (16 MB NOR class, like the W25Q128 on the COOAI board) | Any blank card works, and firmware updates don't depend on the card. About 0.04 g and well under $1 |
| Power | **1S and 2S packs:** 2.8–8.8 V in (see [Power](#power-1s-and-2s)) | 65 mm whoops are mostly 1S; 75 mm whoops are 1S or 2S |
| Power wiring | **Solder pads on the board** (BAT+, GND). Wires go to the AIO's battery pads, or to a pigtail adapter on the battery connector | No connector on the board. The pigtail keeps the AIO untouched |
| Video wiring | **Solder pads on the board** (VID, VG): short wires, VID twisted with VG, to the AIO's camera pad | Same parallel tap as the decoder board: unterminated by default, pseudo-differential with VG |
| Controls | **One small button + one LED.** Records from power-up; tap to stop or start, like stage 1 | A compact SMD tact switch is about 0.02 g |
| USB | **Test pads only** (VBUS, D+, D−, GND, plus a maskrom pad), for development and recovery with a pogo-pin clip. Pilots update firmware from the SD card | See [USB](#usb). The card is the offload path, so pilots never need USB |
| Lighter version | **SD NAND variant, later and optional** | About 0.7 g lighter, but not worth carrying the NAND price risk at release. Same SD bus and software, so it's only a layout change ([NAND variant](#nand-variant-optional-later)) |

## SD socket: Molex 47219-2001

| | |
|---|---|
| Type | microSD, hinged lid, shielded, 8 contacts at 1.1 mm pitch, SMT |
| Size | about 14.5 x 14.6 x 1.9 mm (distributors list 13.6 or 14.6 mm for one side: take the outline from the Molex drawing) |
| Weight | 0.434 g net (Molex part page) |

- The socket's footprint sets the board at about 15 x 17 mm.
- At 1.9 mm it's the tallest part, so it sets the board's total height too.
- Leave room for the lid to swing open on a mounted board, and point the hinge so the card comes out towards a free edge.

## Planned (proposed, not yet confirmed)

- **PCB:** 4 layers, 0.6 mm, about 15 x 17 mm (set by the socket). The socket on the bottom (soldered by hand), everything else on top (assembled by JLC).
- A USB WiFi dongle in host mode is possible later, off the quad, through the USB pads.

```
AIO camera pad ──(VID + VG, twisted)──► TP9950 ──MIPI 2 lanes──► RV1103 ──► H.264/H.265 ──► microSD (hinged socket)
1S/2S battery ──(BAT+, GND)──► buck-boost 3.3 V ──► 1.8 / 1.2 / 0.9 V   ▲  SPI NOR (OS)
MEMS mic ──► RV1103 built-in codec ──────────────────────────────────────┘  IMU (optional) ──SPI──► RV1103
Button, LED ◄──► RV1103 GPIO            USB test pads ◄──► RV1103 OTG (development, maskrom recovery)
```

## Power (1S and 2S)

| | Voltage |
|---|---|
| 1S sagging on a punch-out | down to about 2.8–3.0 V |
| 2S HV fully charged | 8.7 V (2 x 4.35 V) |
| **Input range to design for** | **2.8–8.8 V**; parts rated 16 V or more for margin |

- **First stage: a wide-input buck-boost to 3.3 V** (TPS63070 class: 2–16 V in, small QFN and one inductor).
  - A plain buck can't make 3.3 V from a sagging 1S pack.
  - A low-voltage buck-boost (5.5 V max in) doesn't survive 2S.
  - One buck-boost covers both. It keeps 3.3 V steady through 1S sag, which the TP9950 needs (its AVDD33 minimum is 3.15 V).
- **From 3.3 V:** small bucks for the 0.9 V core and the TP9950's 1.2 V, and an LDO for 1.8 V. The 3.3 V rail carries only about 0.25 A (the whole board is about 0.7 W).
- **Input protection:**
  - Reverse polarity: a P-MOSFET rated 20 V or more, with a gate rated well above 8.8 V or a zener gate clamp. A swapped wire on the pads must not kill the board.
  - A TVS with a standoff voltage just above 8.8 V.
  - Bulk capacitance at the pads.
- **Brownout:** below about 2.8 V the board just loses power. The MPEG-TS clips are power-cut safe already.
- **Wires:** 30–32 AWG is plenty (under 0.3 A). Soldering straight to the AIO's battery pads is the lightest option. A pigtail on the battery connector adds the connector's weight to the quad, but not to the board.

## USB

**A PCB edge can't be the USB plug on this board.**
- A USB-A plug made from the board edge needs a board about 2.0–2.4 mm thick (or a shim), which is heavier than a real connector.
- A USB-C plug can't be made from a board edge at all: a board-edge tongue is the receptacle side, and a plug needs a metal shell and spring contacts.

So the USB pins are just test pads.
- Developers reach them with a pogo-pin clip, which needs no soldering.
- A maskrom pad next to them lets a bricked board be reflashed over USB.
- Pilots update firmware by putting the update file on the SD card.

## Weight budget (estimates)

| Part | Hinged SD (this board) | SD NAND (later variant) |
|---|---|---|
| RV1103G1 SoC (QFN-88, 9 x 9 mm) | 0.15 | 0.15 |
| TP9950 decoder (QFN-40, 5 x 5 mm) | 0.05 | 0.05 |
| Crystals, 24 + 27 MHz (2016 size) | 0.02 | 0.02 |
| Regulators: buck-boost + 2 bucks + LDO, 3 inductors | 0.09 | 0.09 |
| Passives (about 60, mostly 0201/0402) | 0.06 | 0.06 |
| Mic (LGA, about 4 x 3 mm) | 0.02 | 0.02 |
| ESD, TVS, LED, reverse-polarity FET | 0.02 | 0.02 |
| Button (compact SMD tact switch) | 0.02 | 0.02 |
| Solder | 0.03 | 0.03 |
| Wires: VID, VG, BAT+, GND, 30–32 AWG, about 3 cm each | 0.10 | 0.10 |
| OS flash | SPI NOR **0.04** | none (OS on the NAND) |
| Storage | Molex 47219-2001 socket **0.43** (Molex figure) + card **0.25** | SD NAND LGA-8 **0.09** |
| PCB, 4 layers, 0.6 mm (about 0.17 g/cm²) | 15 x 17 mm: **0.43** | 13 x 15 mm: **0.33** |
| **Total** | **≈ 1.7 g** (1.55–2.05) | **≈ 1.0 g** (0.85–1.2) |
| IMU fitted | +0.02 | +0.02 |

All values in grams.

How the numbers were made:
- From part volumes and material densities (FR4 about 1.85 g/cm³, copper 8.96, mould compound about 2).
- Checked against the COOAI board: the same method gives about 4 g for it (26 x 28 mm, assumed 1.6 mm thick, push-push socket and card), and its manual says 3.8 g. So expect about ±20%.
- The socket's weight is the maker's figure, not an estimate.
- To firm up the rest: weigh a microSD card and the COOAI board on a 0.001 g scale, and measure the COOAI board's thickness.

What moves the total:
- **The bare PCB is the heaviest single part,** over a third of the total. 0.4 mm instead of 0.6 mm saves about 0.1 g; 0.8 mm adds about the same.
- The socket sets the board size: its footprint is about as big as all the other parts together. That is about 0.1 g of the SD/NAND difference, on top of the socket and the card.
- Regulators in DFN-1x1 instead of SOT-23-5, and 2016 crystals instead of 3225: about 0.05 g together.

For scale: the COOAI board is 3.8 g, and 0.5 g is about 2% of a 25 g whoop.

## Bitrate and storage

Assumptions:
- About **2.5 minutes recorded per pack**: 2 minutes of flight plus boot and time on the ground, because the DVR records from power-up to unplug.
- A session of 10 packs is about **25 minutes** recorded.
- Each bitrate includes the mic track and the MPEG-TS overhead.

| Bitrate | MB/min | Minutes per GB | Card space per 10-pack session | Sessions on a 32 GB card (about 29 GB usable) |
|---|---|---|---|---|
| 20 Mbit/s H.264 (stage 1 max) | 159 | 6.3 | 4.0 GB | 7 |
| 12 Mbit/s H.264 | 96 | 10.4 | 2.4 GB | 12 |
| 10 Mbit/s H.264 | 80 | 12.5 | 2.0 GB | 14 |
| 8 Mbit/s H.265 | 64 | 15.6 | 1.6 GB | 18 |
| 6 Mbit/s H.265 | 48 | 20.8 | 1.2 GB | 24 |

With a card, space isn't the limit. Bitrate is about picture quality and card wear. Our guess, to be tested: analog noise uses more bits than detail does, so 10–12 Mbit/s H.264 looks close to 20, and 6–8 Mbit/s H.265 matches that.

**Bitrate test:**
- One camera, one recording each at H.264 20 / 12 / 8 Mbit/s and H.265 8 / 6 / 5 Mbit/s.
- Compare them side by side after deinterlacing on a PC.
- Set the `config.txt` defaults from the result.

**Cards for pilots:** "high endurance" or industrial cards (made for continuous recording, better with power cuts) rather than fast consumer cards; 32–64 GB is plenty.

## Getting the best picture from Ant / C03-class cameras

The camera's analog signal sets the quality limit; the DVR's job is to lose nothing.

1. **Gyroflow (IMU fitted):** the biggest improvement for twitchy whoop footage. It needs a lens profile per camera (Gyroflow's chessboard calibrator) and the IMU rigidly near the camera.
2. **Every field recorded** (50/60 fps, as in stage 1). Deinterlace on the PC (bwdif or QTGMC); the single Cortex-A7 can't do a good deinterlacer in real time.
3. **A clean tap:** right at the AIO's camera pad, before the OSD chip, with the VG wire against the ground bounce from 1S motor current.
4. **Decoder and camera settings:** tune the TP9950 comb filter and luma settings against dot crawl; turn camera sharpening down (its ringing compresses badly); store the right aspect ratio for 16:9 cameras.

## NAND variant (optional, later)

- **Storage:** SD NAND on the same SD bus, soldered down. The OS and the recordings share the chip, so no SPI flash.
- **Weight:** about 1.0 g, against about 1.7 g for the SD board.
- **Parts (LCSC listing snapshots, 2026-11; names are in gigabits):**

| Raw size | Usable | Example parts | Package | Price, 1–100 pcs |
|---|---|---|---|---|
| 32 Gbit | 4 GB | CSNP32GCR01-BOW / -AOW | LGA-8, 6.2 x 8 | about $3.3–4.6 (BOW); AOW listings vary more |
| 64 Gbit | 8 GB | CSNP64GCR01-AOW; Zetta ZDSD64GLGEAG as a second source | LGA-8, 7 x 8.5 | about $11.5–14, often out of stock |

- **Capacity:**
  - 4 GB: about 1.5 sessions at 12 Mbit/s H.264, or about 3 at 6 Mbit/s H.265.
  - 8 GB: about 3 sessions at 12 Mbit/s H.264, or about 6 at 6 Mbit/s H.265.
  - 64 Gbit is about the largest SD NAND available; bigger means eMMC (BGA, heavier, and in its own shortage).
- **To check before designing it:**
  - Whether one footprint takes both packages and several vendors (CS, XTX, Zetta, MK).
  - The exact part's cell type (SLC / pSLC / MLC) and write endurance.
  - Its I/O voltage (some XTX parts are 1.8 V only).

## Supply (2026-11)

- NAND makers are moving capacity to high-layer 3D NAND for AI and enterprise SSDs and leaving older MLC/SLC, which is what small embedded flash is made from. Samsung's last MLC shipments were scheduled for June 2026.
- MLC contract prices about doubled in Q1 2026. TrendForce forecast SLC contract prices up 120–170% in the second half of 2026, and expects the NAND market to stay short until supply catches up in 2027.
- microSD cards use mainstream 3D NAND, so they stay easy to buy (prices are up too).
- The RV1103's DRAM is inside the package, and older DRAM is tight as well. LCSC lists the RV1103G1 (C5307358) at about $4, with only 20–50 in stock in the snapshots seen.
- **Buy prototype stock early:** about 10 RV1103s, spare TP9950s, and the SPI NOR.

## Sourcing

For JLC assembly:
- **JLC library / LCSC pre-order** first. Parts wait in your private parts library. The RV1103G1 is there.
- **JLC Global Sourcing:** JLC buys from global distributors for you (about 9–15 days). The parts can only be used on JLC orders, and can't be cancelled once paid.
- **Consignment:** ship parts to JLC yourself (for example Taobao finds: TP9950, mic). Send a few extra for placement losses. Check JLC's current rules before sending, especially for shipments from sellers inside China.
- **[szlcsc.com](https://www.szlcsc.com)** (LCSC's Chinese site) and **Taobao / 1688** through a buying agent, for Chinese parts the Western distributors don't carry.

Finding stock:
- [Octopart](https://octopart.com), [Findchips](https://www.findchips.com), [OEMsecrets](https://www.oemsecrets.com): one part number across all distributors.
- Arrow, Farnell/Newark, TME, RS besides DigiKey and Mouser.
- Brokers only as a last resort, and test every memory chip on arrival: remarked and used flash is common in a shortage.

Home reflow:
- LCSC directly for passives and crystals.
- AliExpress for connectors and tools, not for memory or SoCs.
- A JLC stencil with every board order: the 0.4 mm-pitch QFN-88 needs paste through a stencil.
- **Plan: partial assembly,** like the decoder board. JLC assembles the top side (passives, regulators, RV1103); we solder the consigned parts and the SD socket at home. Solder the socket with an iron or hot air, not on a hot plate, which would reflow the top side too.

## Open questions

- [ ] **SD socket placement:** Molex 47219-2001 chosen. Still open: its exact outline from the Molex drawing, which way the lid opens on a mounted board, and the clearance it needs to swing open.
- [ ] **SPI flash size:** does a minimal RV1103 image fit in 16 MB NOR, or does it need 32 MB? Confirm the RV1103 boots from SPI NOR.
- [ ] **Buck-boost part:** a 2–16 V-in buck-boost that JLC stocks, its efficiency at 3 V and 8.4 V in, and the smallest inductor that handles the peak current at 2.8 V in.
- [ ] **Button:** pick the switch (size, actuation force, side or top press) and where it sits on a mounted board.
- [ ] **SD I/O voltage:** 3.3 V default speed, or 1.8 V UHS? Check the RV1103's SD pin domain.
- [ ] **Bitrate test** (above), then the `config.txt` defaults.
- [ ] **TP9950 comb filter and luma settings** for CVBS.
- [ ] **Board shape and mounting** on 65 mm and 75 mm frames (under the canopy, behind the camera).
- [ ] **Trim idle time before arming** at the start of each clip (software, by detecting a still picture): about 25% more clips per card.
- [ ] **Heat:** the RV1103 encoding on a thin board with little copper, inside a canopy.

## Safety

Bench-test every new board on a current-limited supply with props off before any flight test.

## Sources

- [TrendForce: NAND supply growth to outpace demand in 2027](https://www.trendforce.com/presscenter/news/20260721-13148.html)
- [TrendForce NAND Flash Market Bulletin, Nov. 4, 2026](https://www.trendforce.com/research/download/RP261104YZ)
- [Digitimes: eMMC shortage sends NAND prices soaring](https://www.digitimes.com/news/a20260317PD212/nand-emmc-mlc-supply-production.html)
- [DRAMeXchange: SLC NAND contract price outlook](https://dramexchange.com/WeeklyResearch/PrinterFriendly/2/12765.html)
- [Ginzinger: the 2026 memory crisis for embedded teams](https://www.ginzinger.com/en/knowledge-and-events/techtalk/translate-to-englisch-rampocalypse-now-embedded-edition-2026/)
- [LCSC: CSNP32GCR01-BOW](https://lcsc.com/product-detail/NAND-FLASH_CS-Semiconductor-CSNP32GCR01-BOW_C5440134.html), [CSNP64GCR01-AOW](https://www.lcsc.com/product-detail/NAND-FLASH_CS-Semiconductor-CSNP64GCR01-AOW_C5365291.html), [Zetta ZDSD64GLGEAG datasheet](https://lcsc.com/datasheet/lcsc_datasheet_2410010132_Zetta-ZDSD64GLGEAG-R_C5277948.pdf)
- [LCSC: Rockchip RV1103G1](https://www.lcsc.com/product-detail/C5307358.html)
- [Molex 47219-2001 part page](https://www.molex.com/en-us/products/part-detail/472192001), [RS listing](https://uk.rs-online.com/web/p/memory-card-connectors/8006845)
- [JLCPCB: parts sourcing instructions](https://jlcpcb.com/help/article/pcba-parts-sourcing-instruction), [Global Sourcing](https://jlcpcb.com/help/article/How-to-use-JLCPCB-Global-Sourcing-Parts-Service), [consigning parts](https://jlcpcb.com/help/article/How-to-consign-parts-to-JLCPCB)
