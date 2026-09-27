# AEDIKO motor identification — 2026-09-26

User-confirmed product: [AEDIKO TT motors, ASIN B09N6NXP4H](https://www.amazon.com/dp/B09N6NXP4H).

The seller listing specifies:

- Rated voltage: 3–6 V.
- No-load current: 150 mA ±10%; measurement voltage is not stated alongside it.
- Gear ratio: 1:48.
- Speed at 6 V: 200 RPM ±10%.
- Stall torque at 6 V: 0.8 kg·cm.
- Leads: 200 mm, 28 AWG, advertised male 2.54 mm connectors.

No startup/stall current or winding resistance was found in the listing's
specifications. Stall torque and no-load current do not establish stall current.
The two-motor no-load current cannot be used as the switch making/breaking load.
The board continues to use the existing 3×AA motor supply; sensor power remains
Pico 3V3. Fresh-pack motor voltage must be considered in load qualification.

Next useful evidence is a motor datasheet or an unpowered winding-resistance
measurement for each motor, corrected for meter-lead resistance. V/R gives an
approximation of stationary motor current; brush contact, rotor position, meter
resolution and operating temperature limit that estimate. Actual startup and
reversal tests remain necessary. See [Basicmicro's motor-controller selection
guidance](https://resources.basicmicro.com/motor-controller-selection/).

The advertised male motor leads also require checking against the carrier's
inherited male headers and the user's actual existing adapters/wiring before
connector release. No connector substitution has been made from listing text alone.

The BOM now records the actual motor identity. SW1 and load-qualified routing
remain unresolved; this review does not fabricate a current rating from a
similar-looking motor. No electrical or PCB changes were made.
