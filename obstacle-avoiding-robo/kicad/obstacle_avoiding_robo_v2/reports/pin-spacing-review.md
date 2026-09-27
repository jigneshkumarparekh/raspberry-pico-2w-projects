# Pin spacing recheck — 2026-09-26

Read the saved v2 PCB directly using KiCad pcbnew and measured every adjacent
pad pair in J1–J4, the end-to-end spans, and paired-row coordinates.

| Module | Pads per row | Pitch | Row centers | First-to-last span |
| --- | ---: | ---: | ---: | ---: |
| Raspberry Pi Pico 2 W | 20 | 2.54 mm | 17.78 mm | 48.26 mm |
| SparkFun TB6612FNG ROB-14450 | 8 | 2.54 mm | 15.24 mm | 17.78 mm |

All measurements match the nominal manufacturer geometry.

- Pico socket rows: X=12.61 and X=30.39; pad centers span Y=14.87…63.13.
  Opposite numbering puts Pico physical pins 1 and 40 together at the rear USB end.
- Driver socket rows: X=51.50 and X=66.74; pad centers span Y=20.00…37.78.
  Both rows align without longitudinal offset. Manufacturer CAD confirms VM and
  PWMA are at the same end, matching J3.1 and J4.1. Carrier header numbering is
  not identical to SparkFun's JP1 numbering; the electrical pin functions match.

Sources checked:

- [Raspberry Pi Pico 2 series physical specification, including Pico 2 W](https://datasheets.raspberrypi.com/pico/pico-2-product-brief.pdf)
- [Pico 2 W datasheet](https://datasheets.raspberrypi.com/picow/pico-2-w-datasheet.pdf)
- [SparkFun ROB-14450](https://www.sparkfun.com/sparkfun-motor-driver-dual-tb6612fng-with-headers.html)
- [SparkFun v11c Eagle CAD archive](https://cdn.sparkfun.com/assets/4/0/c/e/4/SparkFun_Motor_Driver-TB6612FNG_v11c.zip)
  Parsed the actual `.brd` XML. Header origins are X=2.54 and X=17.78,
  giving 15.24 mm separation; each eight-pad package uses 2.54 mm pitch.

The motor-driver conclusion applies specifically to the SparkFun ROB-14450
breakout assumed by the inherited project. The name TB6612FNG identifies the
chip and does not establish the geometry of another manufacturer's breakout.

User feedback on 2026-09-26: “Physical fit looks good.” Recorded as a user-reported
fit check. This does not claim independently measured socket heights, soldered
header alignment, full assembled 3D verification or electrical bench tests.
No PCB or schematic changes were required by this spacing review.
