# JLCPCB prototype package — assemble SW1 only

Regenerated 2026-10-03 with approved prototype and connector labels. The user confirmed the updated physical fit and selected
factory assembly of SW1 only. This is a prototype submission package, not
evidence of completed electrical or motor-load qualification. No order has
been submitted and no payment has been made.

## Files to upload

1. PCB/Gerber upload: `obstacle_avoiding_robo_v2-gerbers.zip`.
2. Assembly BOM: `BOM_SW1.csv`.
3. Placement/CPL: `CPL_SW1.csv`.
4. Assembly reference: `assembly-1to1.pdf`, `SW1-orientation.svg` and this note.

`complete-package.zip` is a convenient archive of everything; do not use it
in place of the dedicated Gerber ZIP in the PCB upload field. The general
project `bom.csv` includes user-installed parts and is NOT the factory BOM.

## Board and assembly choices

- Two copper layers, 80 × 65 mm outer outline; 1.6 mm FR-4 board.
- Prototype quote assumption: 1 oz outer copper, green mask, white silkscreen,
  lead-free HASL. Verify these choices and costs in the quote; no quantity or
  shipment has been purchased. Trace thermal performance is not bench-qualified.
- Internal antenna opening: 14 × 10 mm. Fabricator must review internal corner
  tooling radii against the supplied outline.
- One central 3.2 mm **non-plated** mounting hole at (40,32.5) mm from upper-left.
- SW1 requires three **plated slots**, 1.2 × 2.4 mm, 4.70 mm center pitch.
- Top-side assembly: exactly one K3-1391A-51 / **C92655** per board, reference SW1.
- J1–J8 are left unpopulated by JLCPCB; the user installs sockets/connectors,
  then plugs in the Pico, motor driver and sensor. No solder paste layer or
  stencil file is supplied because this assembly contains only a through-hole part.

## Switch orientation: check the vendor preview

The board's FRONT/sensor edge is at the top in the top view. SW1 is near the
bottom/rear edge, center **X=51 mm, Y=59 mm measured downward** from upper-left.
Its long dimension runs left–right; actuator is on the top/component side.

| Carrier pad | Top-view X | Top-view Y downward | Connection |
|---:|---:|---:|---|
| 1, left | 46.30 mm | 59.00 mm | Switched battery output |
| 2, middle | 51.00 mm | 59.00 mm | Battery positive input/common |
| 3, right | 55.70 mm | 59.00 mm | Unconnected; still solder the terminal |

The CPL uses the same origin as the Gerbers/drills, with positive Y upward:
**SW1 = (51.000, -59.000) mm, Top, 0 degrees**. Negative Y is intentional.
Do not change just the CPL origin or sign independently of the Gerbers.

The 0-degree value describes our custom footprint. JLCPCB's component-library
rotation has not been matched through an uploaded preview. Confirm the body is
horizontal and all three pins land on these slots; apply any required vendor
rotation correction in the preview. Refer to the supplied manufacturer drawing
for terminal numbering. Manufacturer datasheet title is K3-1391A; selected
catalog variant is K3-1391A-51. Have the assembly review confirm the exact part
fits these slots before authorizing production.

ON connects carrier pads 1–2; OFF connects 2–3. The manufacturer drawing does
not establish slider direction relative to its contact diagram. Check continuity
after assembly before marking a directional ON/OFF arrow.

## Quote review and prototype validation

JLCPCB's C92655 page lists through-hole/wave-solder assembly for Economic and
Standard PCBA. Actual stock, pricing, tooling rails/panelization and service
eligibility must be confirmed by the quote. Ensure exactly SW1 is selected
for placement; reject automatic substitutions unless separately reviewed.

The board legend now says `V2 PROTOTYPE`. Driver socket ends identify GND,
PWMA and VM; L1/L2/R1/R2 were removed and the J6/MOTOR A/B labels moved closer
to the connector. This package is for prototype manufacture and assembly
review, not a production-qualified release. Use the newly generated ZIP;
any previously extracted Gerber folder is an older copy and is not refreshed.

ERC, DRC, schematic parity, drill geometry and v1 hash checks are included.
The 2026-10-02 physical fit is user-reported. Switch DC endurance and simultaneous
motor startup/stall demand remain unverified, as previously accepted for the
prototype. Record assembly, power, motor, sensor and temperature tests in the
project's `bench-test.md`. Disconnect the battery before USB programming;
USB also energizes motor VM, so disconnect motors for programming.

## References checked 2026-10-02

- [C92655 assembly listing](https://jlcpcb.com/partdetail/Korean_HropartsElec-K3_1391A51/C92655)
- [JLCPCB BOM format](https://jlcpcb.com/help/article/bill-of-materials-for-pcb-assembly)
- [JLCPCB CPL format](https://jlcpcb.com/help/article/pick-place-file-for-pcb-assembly)

Regenerate using KiCad's bundled Python: `export_review.py`, then
`package_jlcpcb.py`. The package script checks freshness, runs `verify_v2.py`,
checks the ZIP contents and writes source/output SHA-256 hashes in `manifest.json`.
