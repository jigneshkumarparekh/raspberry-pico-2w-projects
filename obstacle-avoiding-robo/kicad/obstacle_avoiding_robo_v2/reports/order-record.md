# JLCPCB prototype order — 2026-10-03

User confirmed the order was placed on 2026-10-03. No order number or receipt
has been supplied. The last reviewed checkout showed:

- Five 80 × 65 mm, two-layer, 1.6 mm FR-4 boards, 1 oz copper.
- Green solder mask, white silkscreen, lead-free HASL.
- Top-side assembly of SW1 only: K3-1391A-51, C92655, one per board.
- All J1–J8 connectors left unpopulated.
- UPS Express Saver (DDP); displayed total $56.68.
- Production-file and parts-placement confirmation enabled.
- Assembly remark requests terminal fit verification for three 1.2 × 2.4 mm
  plated slots at 4.70 mm pitch.

The JLCPCB bottom-view preview showed all three switch terminals aligned with
the slots. This visual review does not replace the manufacturer's fit review.

The submitted-design snapshot is preserved in `../jlcpcb_prototype/`, including
the Gerber ZIP, BOM, CPL, check reports and SHA-256 manifest. Its manifest and
README describe the pre-order packaging state; they have been preserved rather
than rewritten after submission. This record supersedes their order-status text.

Fresh ERC/DRC checks passed with zero errors/warnings, unconnected items or
schematic parity issues. All 26 v1 file hashes remained unchanged.

Pending: vendor production/placement review, delivery, assembly of remaining
connectors/modules, and electrical/motor-load bench testing. Any subsequent
design revision must be distinguished from this ordered snapshot.
