# V2 check summary — NOT RELEASED

KiCad 10.0.4, 2026-09-26. See the raw reports and export-log.json for tool results.

| Check | Result |
| --- | --- |
| ERC | 0 errors, 0 warnings; no ignored checks |
| Ordinary PCB layout rules | 0 violations |
| PCB connectivity | 29 unconnected items — unrouted design, release blocked |
| Schematic/PCB parity | 0 mismatches; SW1 present |
| Board outline | 80 × 65 mm; internal antenna aperture 14 × 10 mm |
| Mounting | One 3.2 mm NPTH at (40;32.5) mm; 8 mm clearance area |
| Drill exports | One NPTH hit verified; three plated switch slots in PTH file |
| Socket spacing | Pico 17.78 mm; driver 15.24 mm |
| Sensor | RCWL-1601 vertical socket centered at X=40 mm; rear-view pin order checked |
| Electrical topology | Battery → SW1 → shared motor VM and Pico VSYS; D1 removed |
| GPIO/netlist | Existing GPIO assignments retained; all populated PCB pads match exported netlist |
| V1 preservation | All 26 file SHA-256 hashes unchanged, including original fabrication outputs |
| 3D review | Carrier/socket/connector render regenerated; complete mounted assembly not modeled |
| Print drawing | PDF inspected digitally at 1:1 scale; user reports physical fit looks good; detailed measurements not supplied |
| Sensor depth and chassis fit | NOT physically verified |
| Power/motor/sensor bench tests | NOT performed |

SW1 K3-1391A-51 and its footprint are implemented. DC load validation,
routing and ground fills remain pending. The central mounting hole and switch
need a new physical fit check; the prior user fit report predates these changes.
The switch body has a 2D envelope but no 3D model. Slider direction requires
a continuity check; silkscreen labels the ON/OFF contact pairs.

D1 was removed at the user's request on 2026-09-26. Netlist checks confirm that
SW1.1, driver J3.1 and Pico J2.19 share VBAT_SW, with no separate PICO_VSYS net
or D1 component. The BOM, local libraries and regenerated review outputs agree.
All 26 v1 file hashes remain unchanged.

Programming procedure: physically unplug the battery before USB connection.
USB energizes motor VM even with SW1 OFF; disconnect motors for programming.
No simultaneous USB/battery operation is supported by this revised design.

No inherited exclusions are used. The intentionally unfinished connectivity
findings are documented blockers, not waived checks.
