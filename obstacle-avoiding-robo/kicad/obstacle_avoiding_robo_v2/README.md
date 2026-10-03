# V2 — routed prototype for switch-only assembly review

This independent KiCad 10 project implements the fixed mounting geometry,
RCWL-1601 sensor placement, module relocation, and revised power schematic.
SW1 is selected as Korean Hroparts K3-1391A-51 (C92655);
its local footprint and SPDT schematic are implemented. The installed
TT motors' combined startup/stall current still requires validation. The PCB is
fully routed and passes ERC, DRC and connectivity checks. The
[JLCPCB prototype package](jlcpcb_prototype/README.md) contains fresh Gerbers,
drills and SW1-only assembly files for quotation and vendor preview. Electrical
load qualification remains pending; this is not a qualified production release.

The user confirmed Adafruit product 4007, low-voltage sensor operation,
AEDIKO TT motors (Amazon ASIN B09N6NXP4H), the SparkFun driver board, and no known
chassis clearance limit. On 2026-10-02 the user confirmed that updated physical fit looks
good. See `reports/motor-spec-review.md` for the motor listing and remaining
current-data gap. “3V” sensor operation is
implemented using the existing Pico **regulated 3.3 V** output. The unchanged
3×AA pack supplies the motor branch; it is not a regulated 3 V source.

## Open and review

- Open `obstacle_avoiding_robo_v2.kicad_pro`.
- `review_outputs/schematic.pdf`: power circuit and existing GPIO assignments.
- `review_outputs/assembly-1to1.pdf`: dimensioned full-size placement drawing.
- `review_outputs/carrier-3d.png`: carrier, sockets, connectors only.
  It does **not** contain complete modules, screws, standoffs or the chassis;
  it cannot establish assembled clearances.
- `bom.csv`: draft parts list, including the selected switch.
- `reports/switch-selection.md`: switch selection and remaining implementation work.
- `reports/erc.rpt`, `reports/drc.json`: fresh, unsuppressed KiCad reports.
- `reports/verification.json`: geometry, netlist, drill and v1-hash checks.
- `sources/`: downloaded sensor drawing and orientation photographs.

All symbol and footprint table references are project-relative. The used KiCad
footprints, symbols and socket/connector models are copied locally.
`V2.pretty` and `3dmodels` must travel with the project. Standard library assets
retain their upstream KiCad licensing; see `sources/README.md`.

## Mechanical layout

Coordinates are in millimetres from the upper-left corner, with +X to the right
and +Y toward the rear. The upper 80 mm edge is FRONT. Overall size is 80 × 65 mm.

| Hole | X | Y | Drill | Clearance |
| --- | ---: | ---: | --- | --- |
| H1 | 40 | 32.5 | 3.2 mm NPTH | 8 mm diameter, both sides |

The user replaced the four-hole pattern with one central mount. The chassis
needs a locating feature to prevent rotation, and sufficient support to avoid
board flex while inserting modules or using the switch. The hole has front and back
8 mm courtyards. All-layer rule areas prohibit copper, pads, tracks, vias and
zone fills outside each bore up to at least radius 4 mm. A small opening in
each rule area accommodates its intended NPTH pad; ordinary drill clearance
rules still prohibit copper in the bore. Component placement is checked by
both courtyards and the explicit module-envelope checks in `verify_v2.py`.
Add courtyards for any newly selected hardware and repeat those checks.

The Pico is along the left side, rotated 180 degrees from v1. Its nominal
21 × 51 mm envelope is X=11…32, Y=13.5…64.5. USB exits at the rear; BOOTSEL
must remain reachable from above. J1/J2 retain 17.78 mm row spacing and opposite
pin numbering. The antenna now sits over a **14 × 10 mm internal cutout** at
X=14.5…28.5, Y=12.5…22.5, with an all-layer keepout. This is an internal aperture,
not an edge notch: Raspberry Pi recommends edge placement for RF performance.
Check actual antenna alignment and RF performance, and keep chassis material,
wires, battery hardware and fasteners away from that volume. The rectangular
cutout still needs the fabricator's internal-corner/tool-radius review.

J3/J4 retain the SparkFun ROB-14450 module's 15.24 mm paired-socket spacing and
orientation. Its nominal envelope is X=48.96…69.28, Y=18.73…39.05, adjacent to the
right-edge left/right motor connectors. Battery J7 is near the rear-right.
SW1 is centered at (51,59), with overall envelope X=41.2…60.8, Y=55.7…62.3.
Its three plated slots are 1.2 × 2.4 mm on 4.70 mm pitch. Pin 2 receives battery
positive; pin 1 feeds VBAT_SW; pin 3 is unconnected. Silkscreen identifies
ON: 1-2 / OFF: 2-3. The drawing does not map slider direction to contacts;
verify this by continuity before adding directional chassis labels.
No switch 3D model is supplied; its body is represented in the 2D drawing.

### Confirmed sensor

[Adafruit 4007](https://www.adafruit.com/product/4007) is **RCWL-1601**, not a
standard 5 V HC-SR04. Adafruit specifies 3–5.5 V supply, 2.2 mA typical current,
logic levels matching the supply and HC-SR04 software compatibility. No firmware
or GPIO changes are made. Its drawing shows a 40 × 18 mm PCB, with 7.62 mm
between the outer pins of the four-pin 2.54 mm-pitch header.

The supplied male header is right-angled relative to the sensor PCB; a vertical
female socket on the carrier makes the sensor upright. The transducer PCB spans
X=20…60, centered on X=40. With the faces pointing FRONT, the carrier's top view
has **GND, ECHO, TRIG, VCC from left to right**. From in front, looking toward the
transducer faces, that order reverses to VCC, TRIG, ECHO, GND. J8 pin 1 is at
(43.81,4), and pin 4 at (36.19,4). Silk labels T and E mean TRIG and ECHO.

The drawing supplies PCB width/height but not the full assembly depth, bend
offset, mating insertion depth or socket stack height. The projected outline
X=20…60, Y=-15…5 is an **unverified depth allowance**, not a certified mechanical
envelope. Measure the actual sensor/socket combination before release. Verify
that the complete assembly, including transducers, is centered and upright and
that the outward sensing cone is unobstructed. The 3D carrier preview does not
prove this fit.

## Power circuit

```text
J7.1 BAT+ ── VBAT_RAW ── SW1 ── VBAT_SW ── J3.1 motor VM
                                    │
                                    └── Pico VSYS ── J2.19
J7.2 BAT− ── common GND
Pico 3V3  ── driver logic and RCWL-1601
```

D1 was removed at the user's request on 2026-09-26. Pico VSYS and motor VM
now share VBAT_SW directly. There is no external diode to purchase or solder.

The user will physically unplug the battery before USB programming and will
not connect both supplies together. SW1 OFF alone is not the programming
procedure: USB feeds Pico VSYS through the Pico's onboard diode, so it also
energizes motor VM regardless of SW1 position. Disconnect the motors during
USB programming to avoid motor current or motion from automatically running
firmware. With SW1 ON, USB also reaches the empty battery-positive connector.
OFF disconnects battery operation; it is not an overall cutoff while USB is present.

SW1 is the user-selected K3-1391A-51 through-hole SPDT slide switch for
this prototype. Its supplied datasheet specifies **5 A at 120 VAC only**;
no DC rating is established. The user accepted evaluating this lower-cost
part with the actual battery and motor load. This is a prototype selection,
not a claim of manufacturer-qualified DC motor switching. See
`reports/switch-selection.md` and `sources/C92655.pdf`.
Routed widths are 2 mm for the main battery path, 1.2 mm for motor outputs,
1 mm for the VSYS branch and 0.6 mm for 3V3, with short 0.3 mm socket escape
sections. Ground returns use copper planes on both sides. These dimensions
still require current and temperature validation with the actual motors.

## Check status and remaining work

No inherited ERC/DRC exclusions are applied. Previously ignored checks were
restored as warnings; their original settings are recorded in
`reports/inherited-check-audit.json`. Connector footprint filters were adapted
to the local V2 library instead of suppressing mismatch warnings.

Fresh checks on 2026-10-02 show **zero ERC errors/warnings, zero DRC violations,
zero unconnected items and zero schematic/PCB parity issues**. The switch
footprint, plated slots and central NPTH are included. These checks do not
validate switch current capacity or assembled electrical performance.

Prototype review and subsequent qualification:

1. Obtain the actual motor part specification or measure startup/stall current
   at the highest intended fresh-pack voltage, including simultaneous startup
   and reversal. Verify that the existing driver and battery wiring are suitable.
2. Check switch terminal fit and slider direction on a physical sample. Validate
   DC switching performance on the assembled prototype.
3. Confirm sensor/socket depth and height, the central screw/standoff and chassis anti-rotation support, underside
   lead clearance, USB cable access, BOOTSEL access, antenna clearance and chassis
   fit. Print `assembly-1to1.pdf` at **100% / actual size** and measure the 80 × 65 mm
   outline and central hole offsets of 40 and 32.5 mm. The user confirmed
   updated physical fit on 2026-10-02; detailed measurements were not recorded.
4. Review the routed motor, battery and signal paths against the measured
   current and manufacturing stackup. Keep motor paths short, separate signal
   paths from motor current returns, and preserve all keepouts.
5. Run full ERC and DRC with schematic parity; require no unexplained findings,
   no missing footprints and zero unconnected pads. Re-export every artifact
   and rerun geometry, netlist, drill and v1-hash checks.

After assembly, record actual results in `bench-test.md`. None of the power,
backfeed, sensor, motor, thermal or supply-stability bench tests has been run.
Prototype manufacturing files are packaged in `jlcpcb_prototype/`; JLCPCB's
component orientation preview and quote remain to be reviewed before ordering.

## Reproduce the draft

Run the following from this directory, using KiCad 10's bundled Python:

```sh
/Applications/KiCad/KiCad.app/Contents/Frameworks/Python.framework/Versions/3.9/bin/python3 build_v2.py
/Applications/KiCad/KiCad.app/Contents/Frameworks/Python.framework/Versions/3.9/bin/python3 route_v2.py
/Applications/KiCad/KiCad.app/Contents/Frameworks/Python.framework/Versions/3.9/bin/python3 export_review.py
/Applications/KiCad/KiCad.app/Contents/Frameworks/Python.framework/Versions/3.9/bin/python3 verify_v2.py
```

`build_v2.py` rebuilds this draft from v1, so it overwrites manual v2 schematic
and placement changes. It requires the stored v1 hash baseline and refuses to
rebuild if v1 differs. `export_review.py` records nonzero check results instead
of disguising them as passes. `verify_v2.py` checks only the stated invariants;
its PASS is not a fabrication release. No script writes inside the v1 folder.
