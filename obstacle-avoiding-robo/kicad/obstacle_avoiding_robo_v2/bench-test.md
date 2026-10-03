# Physical fit confirmed; electrical bench verification pending

The user confirmed updated physical fit on 2026-10-02. Detailed dimensional
measurements were not supplied, so the individual checks below remain unrecorded.
The PCB is routed and passes ERC/DRC. This document records electrical tests to
perform on the prototype; it contains no claimed electrical measurement results.

| Check | Record | Result |
| --- | --- | --- |
| Actual motors and battery | MPN if available; cell chemistry; fresh-pack voltage | NOT MEASURED |
| Each motor startup/stall | Voltage, current peak/duration, test method | NOT MEASURED |
| Simultaneous start/reversal | Combined current, VM minimum, VSYS minimum, resets | NOT MEASURED |
| Current-rated switch | K3-1391A-51 selected; DC rating, margin and ON/OFF direction | VALIDATION PENDING |
| Print scale and holes | 80x65 outline; one 3.2mm NPTH at (40;32.5); chassis anti-rotation support | NOT PHYSICALLY CHECKED |
| Mechanical stack | Screw head, standoff diameter/height, lead-tail clearance | NOT CHECKED |
| Module fit | Socket spacing, polarity, seating, retained module overhangs | NOT CHECKED |
| Sensor | 40mm centerline, upright/front direction, actual depth and height | NOT CHECKED |
| Access | USB plug/cable, BOOTSEL, switch actuator with chassis assembled | NOT CHECKED |
| Antenna | Aperture alignment; clear volume; operational RF range | NOT CHECKED |

Use the actual battery and existing firmware. Keep the wheels clear during
initial motor tests and use brief, controlled/current-limited stall measurements
to avoid damaging the motors or driver. Record the test voltage; a current
measured at 3 V does not establish the load at a fresh 3xAA voltage.

| USB | Battery | SW1 | Expected behavior to verify | Result |
| --- | --- | --- | --- | --- |
| Absent | Present | OFF | Pico, sensor, logic and motor VM unpowered after discharge | NOT TESTED |
| Absent | Present | ON | Pico/sensor/logic and VM powered; sensor/motors operate | NOT TESTED |
| Present | Absent | OFF | Pico/sensor/logic AND motor VM powered; motors disconnected | NOT TESTED |
| Present | Absent | ON | Same; empty battery-positive connector is also energized | NOT TESTED |
| Present | Present | Either | Not an allowed operating/test configuration | DO NOT PERFORM |

D1 was removed at the user's request. Physically unplug the battery before
connecting USB; disconnect motors for programming. SW1 OFF does not prevent
USB from powering VM. Verify separate battery-only and USB-only behavior; do
not perform the previous simultaneous-supply/backfeed-protection test because
this design has no external supply isolation. User reports physical fit looks
good; detailed measurements and the electrical tests here remain unrecorded.

Measure sensor readings over the intended distance range and while both motors
start, reverse and brake. Monitor VM, VSYS and 3V3 with suitable instrumentation;
record dropouts, resets, wiring/connector/switch heating, and driver thermal
behavior. Repeat battery-powered motor tests at the lowest intended battery voltage, with USB unplugged.

Tester / date / board revision: **pending**.
