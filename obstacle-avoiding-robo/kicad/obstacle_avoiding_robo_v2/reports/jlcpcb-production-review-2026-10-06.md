# JLCPCB production-file review — 2026-10-06

Reviewed `Downloads/obstacle_avoiding_robo_v2-gerbers_Y5.zip` for PCB
Y5-12962585A. No project geometry or submitted manufacturing files changed.

## Verified

- All ten original files in the vendor ZIP's `yg/` directory match the
  submitted Gerber/drill ZIP byte-for-byte.
- Inspected processed `ok/` Gerbers and the embedded CAM archive, not just
  the original files. CAM coordinates use a bottom-left origin, with Y up.
- Processed outline remains approximately 80 × 65 mm. Antenna opening
  remains 14 × 10 mm at the original position (rounding below 0.001 mm).
- Center mounting hole remains at (40,32.5) mm from upper-left. CAM tool
  table explicitly specifies NON_PLATED and 3.20 mm finished size; the
  machining tool is 3.25 mm.
- Component header holes retain 1.00 mm finished size (1.15 mm drill tool).
- Switch slots are explicitly PLATED: 1.20 mm finished width with 1.20 mm
  straight path, giving 2.40 mm overall finished length. Tool width is
  approximately 1.351 mm. Centers remain (46.3,59), (51,59), (55.7,59) mm,
  matching 4.70 mm pitch within CAM coordinate rounding.
- All original copper flash centers are retained: 125 per layer. All
  original straight-track endpoint pairs are retained: 95 top, 91 bottom.
  Copper widths/pads were enlarged by approximately 0.015 mm in the sampled
  aperture definitions, consistent with etch compensation.

## CAM additions and limits

- Two approximately 1.152 mm non-plated holes added near the bottom-left
  and top-right corners: approximately (1.558,63.442), (78.437,1.558) mm
  from upper-left. These lie outside the documented module envelopes.
- Four 0.65 mm holes lie inside the antenna cutout near its corners; their
  purpose appears to be machining assistance. They do not intrude beyond
  the nominal cutout bounds except for coordinate-rounding scale differences.
- CAM copper includes added clearance features and modified polygon data.
  This review is not a full polygon-equivalence or independent CAM-netlist
  connectivity test; source KiCad ERC/DRC results apply to the submitted design.
- This is a PCB fabrication archive. It does not establish final PCBA
  placement approval or switch fit acceptance by the assembly engineer.

No blocking discrepancy found in the dimensions, plating classifications,
original pad/track coordinates, or added-hole locations checked above.
The PCB production-file confirmation and final PCBA DFM confirmation are
separate review steps; the screenshot exposes the former only.
