# Source provenance

Accessed 2026-09-25. The user identified the installed sensor as Adafruit 4007.

- [Adafruit RCWL-1601 product and electrical specifications](https://www.adafruit.com/product/4007)
- [Sensor mechanical drawing](https://cdn-shop.adafruit.com/product-files/4007/4007_diagram.png)
  → `rcwl1601-diagram.png`: 40x18 mm PCB, outer header-pin spacing 7.62 mm.
- [Sensor front photograph](https://cdn-shop.adafruit.com/970x728/4007-05.jpg)
  → `rcwl1601-front.jpg`: transducer-side pin labels and right-angle header.
- [Sensor rear photograph](https://cdn-shop.adafruit.com/970x728/4007-06.jpg)
  → `rcwl1601-back.jpg`: mating-pin orientation.
- [Raspberry Pi Pico 2 datasheet](https://datasheets.raspberrypi.com/pico/pico-2-datasheet.pdf),
  section 5.5: external supply via an additional Schottky diode.
- [Raspberry Pi Pico 2 W datasheet](https://datasheets.raspberrypi.com/picow/pico-2-w-datasheet.pdf),
  mechanical specification/keep-out and section 3.5: exact installed module's
  antenna aperture and diode-OR guidance.
- [ST 1N5817/18/19 datasheet](https://www.st.com/resource/en/datasheet/1n5817.pdf):
  historical reference for the removed D1; not used in the current design.

Driver module dimensions and pin assignments are inherited from the existing
project (SparkFun ROB-14450); the user subsequently confirmed the SparkFun board.
On 2026-09-26 the user identified the motors using the
[AEDIKO listing, ASIN B09N6NXP4H](https://www.amazon.com/dp/B09N6NXP4H).
It specifies 150mA +/-10% no-load current but no startup/stall current. No other
vendor's TT stall-current value is attributed to these motors. The user reported
that physical fit looks good; no measured chassis-clearance specification was supplied.

Local connector and hole footprints, symbols, and component STEP models
derive from the installed KiCad 10.0.4 standard libraries in
`/Applications/KiCad/KiCad.app/Contents/SharedSupport`. Footprint filters were
adapted for V2; hole courtyards were enlarged to 8 mm and added on the back.
KiCad library assets are distributed under
[CC BY-SA 4.0 with the KiCad libraries exception](https://www.kicad.org/libraries/license/).
Adafruit source drawings/photos retain their original ownership; they are
reference material, not original project artwork.
