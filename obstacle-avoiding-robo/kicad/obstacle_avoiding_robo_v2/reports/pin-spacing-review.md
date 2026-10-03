# Pin spacing recheck — 2026-10-03

Read the saved v2 PCB directly using KiCad pcbnew and measured every adjacent
pad pair in J1–J4, the end-to-end spans, and paired-row coordinates.

| Module | Pads per row | Pitch | Row centers | First-to-last span |
| --- | ---: | ---: | ---: | ---: |
| Raspberry Pi Pico 2 W | 20 | 2.54 mm | 17.78 mm | 48.26 mm |
| SparkFun TB6612FNG ROB-14450 | 8 | 2.54 mm | 15.24 mm | 17.78 mm |

All measurements match the nominal manufacturer geometry.

Rechecked the current saved PCB on 2026-10-03 after silkscreen edits. Downloaded
and parsed SparkFun's original v11c CAD again: JP1 origin (2.54,1.27), R90;
JP2 origin (17.78,19.05), R270. Transforming the eight 2.54 mm-pitch pads
gives aligned rows 15.24 mm apart with 17.78 mm first-to-last span.

Additional current-board checks:

| Part | PCB geometry | Reference / conclusion |
| --- | --- | --- |
| RCWL-1601 J8 | 2.54 mm pitch; 7.62 mm outer-pin span | Matches supplied Adafruit sensor drawing |
| K3-1391A-51 SW1 | 4.70 mm pitch; 9.40 mm outer-terminal span | Matches supplied C92655 family drawing |
| SW1 plated slots | 1.20 × 2.40 mm | Drawing terminal section 0.80 × 2.00 mm; nominal clearance provided; fabrication tolerances and vendor fit review still apply |
| Motor/battery headers J5–J7 | 2.54 mm pitch; 1.00 mm drilled holes | Standard 2.54 mm headers; no exact purchased connector MPN supplied |
| Module sockets J1–J4 and J8 | 1.00 mm drilled holes | Hole fit depends on selected socket solder-tail dimensions; module pin geometry alone does not specify these tails |

Pitch and row spacing are center-to-center measurements. User's successful
full-size print/component comparison supports the nominal geometry result;
this is not a measurement of solder-tail fit or connector insertion height.
PCB, routing, Gerbers and order-package files were not changed by this review.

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
