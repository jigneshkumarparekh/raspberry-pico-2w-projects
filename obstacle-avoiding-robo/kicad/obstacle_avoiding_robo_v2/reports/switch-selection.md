# SW1 selection — 2026-09-26

The user selected **Korean Hroparts K3-1391A-51**, JLCPCB/LCSC **C92655**,
for the prototype, replacing the earlier E-Switch selection.

Source: user-supplied datasheet, archived at `../sources/C92655.pdf`.
[Product listing](https://jlcpcb.com/partdetail/Korean_HropartsElec-K3_1391A51/C92655).
The drawing title is K3-1391A; the listing identifies the -51 variant.

- Rating: **5 A at 120 VAC**. No DC rating is specified.
- Three-terminal SPDT slide switch; use the middle common and one outer
  terminal for battery ON/OFF. Leave the other outer terminal unconnected.
- Overall outline: 19.6 × 6.6 mm; adjacent terminal pitch: 4.70 mm.
- Actuator travel: 2.40 mm. Verify the complete terminal shape and tolerances
  from the drawing when sizing PCB holes; pitch alone is insufficient.

The user accepted this as a lower-cost prototype candidate with DC load
validation pending. The AC rating does not establish a DC current rating
or motor-switching endurance. Combined motor startup/stall current remains
unmeasured. Check voltage drop, heating and reliable switching with the
actual assembled load; a short bench test does not establish lifetime.

Implemented: local SPDT symbol and footprint at (51,59) mm, with pins
1/2/3 at X=46.3/51/55.7 mm. Pin 2 is battery positive, pin 1 switched power,
and pin 3 explicitly unconnected. Plated slots are 1.2 × 2.4 mm, pads
2.2 × 3.4 mm, with 0.5 mm body courtyard allowance. Physical fit still needs
checking against a sample. ON: 1-2 / OFF: 2-3 appears on silkscreen; the drawing
does not explicitly establish slider direction, so confirm it by continuity.
There is no switch 3D model; use the 2D assembly drawing for its envelope.

The user also replaced four corner holes with one central 3.2 mm NPTH at
(40,32.5) mm with 8 mm screw clearance on both sides. Provide chassis support
and an anti-rotation feature. No external isolation diode; follow the battery
disconnection procedure for USB. Review exports regenerated; board unrouted.
