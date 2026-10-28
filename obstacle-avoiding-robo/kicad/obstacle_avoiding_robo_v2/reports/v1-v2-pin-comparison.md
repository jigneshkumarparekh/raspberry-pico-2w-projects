# V1 versus V2: complete PCB pin comparison

Checked on 2026-10-18 by reading pad net assignments directly from:

- V1: `kicad/obstacle_avoiding_robo/obstacle_avoiding_robo.kicad_pcb`
- V2: `kicad/obstacle_avoiding_robo_v2/obstacle_avoiding_robo_v2.kicad_pcb`

## Conclusion

All motor-control GPIOs, ultrasonic signals, motor outputs, 3.3 V connections, and carrier grounds match. No direction inputs or trigger/echo pins were exchanged. The functional electrical change is the battery-positive switch: V1 connects battery positive directly to Pico VSYS and driver VM; V2 inserts SW1 between battery positive and that shared supply.

This comparison verifies design pad assignments, not continuity or solder quality on the delivered board, module seating, external motor-wire polarity, or the firmware installed on the Pico.

## Complete connector comparison

J1 pad n corresponds to Pico physical pin n. J2 pad n corresponds to physical pin n+20. GPIO numbers are not physical pin numbers. Unconnected includes blank V1 nets and explicit V2 unconnected-pad nets.

### J1

| Carrier pad | Pico physical pin | V1 net | V2 net | Comparison |
|---|---:|---|---|---|
| J1.1 | 1 | Unconnected | Unconnected | Same |
| J1.2 | 2 | Unconnected | Unconnected | Same |
| J1.3 | 3 | /GND | /GND | Same |
| J1.4 | 4 | Unconnected | Unconnected | Same |
| J1.5 | 5 | Unconnected | Unconnected | Same |
| J1.6 | 6 | Unconnected | Unconnected | Same |
| J1.7 | 7 | Unconnected | Unconnected | Same |
| J1.8 | 8 | /GND | /GND | Same |
| J1.9 | 9 | /GPIO6_BIN2 | /GPIO6_BIN2 | Same |
| J1.10 | 10 | /GPIO7_BIN1 | /GPIO7_BIN1 | Same |
| J1.11 | 11 | /GPIO8_PWMB | /GPIO8_PWMB | Same |
| J1.12 | 12 | Unconnected | Unconnected | Same |
| J1.13 | 13 | /GND | /GND | Same |
| J1.14 | 14 | Unconnected | Unconnected | Same |
| J1.15 | 15 | Unconnected | Unconnected | Same |
| J1.16 | 16 | /GPIO12_STBY | /GPIO12_STBY | Same |
| J1.17 | 17 | /GPIO13_AIN2 | /GPIO13_AIN2 | Same |
| J1.18 | 18 | /GND | /GND | Same |
| J1.19 | 19 | /GPIO14_AIN1 | /GPIO14_AIN1 | Same |
| J1.20 | 20 | /GPIO15_PWMA | /GPIO15_PWMA | Same |

### J2

| Carrier pad | Pico physical pin | V1 net | V2 net | Comparison |
|---|---:|---|---|---|
| J2.1 | 21 | /GPIO16_TRIG | /GPIO16_TRIG | Same |
| J2.2 | 22 | /GPIO17_ECHO | /GPIO17_ECHO | Same |
| J2.3 | 23 | /GND | /GND | Same |
| J2.4 | 24 | Unconnected | Unconnected | Same |
| J2.5 | 25 | Unconnected | Unconnected | Same |
| J2.6 | 26 | Unconnected | Unconnected | Same |
| J2.7 | 27 | Unconnected | Unconnected | Same |
| J2.8 | 28 | /GND | /GND | Same |
| J2.9 | 29 | Unconnected | Unconnected | Same |
| J2.10 | 30 | Unconnected | Unconnected | Same |
| J2.11 | 31 | Unconnected | Unconnected | Same |
| J2.12 | 32 | Unconnected | Unconnected | Same |
| J2.13 | 33 | Unconnected | Unconnected | Same |
| J2.14 | 34 | Unconnected | Unconnected | Same |
| J2.15 | 35 | Unconnected | Unconnected | Same |
| J2.16 | 36 | /3V3 | /3V3 | Same |
| J2.17 | 37 | Unconnected | Unconnected | Same |
| J2.18 | 38 | /GND | /GND | Same |
| J2.19 | 39 | /VSYS_VM_3xAA | /VBAT_SW | Shared supply after switch |
| J2.20 | 40 | Unconnected | Unconnected | Same |

### J3

| Carrier pad | Pico physical pin | V1 net | V2 net | Comparison |
|---|---:|---|---|---|
| J3.1 | — | /VSYS_VM_3xAA | /VBAT_SW | Shared supply after switch |
| J3.2 | — | /3V3 | /3V3 | Same |
| J3.3 | — | /GND | /GND | Same |
| J3.4 | — | /AO1_LEFT_MOTOR | /AO1_LEFT_MOTOR | Same |
| J3.5 | — | /AO2_LEFT_MOTOR | /AO2_LEFT_MOTOR | Same |
| J3.6 | — | /BO2_RIGHT_MOTOR | /BO2_RIGHT_MOTOR | Same |
| J3.7 | — | /BO1_RIGHT_MOTOR | /BO1_RIGHT_MOTOR | Same |
| J3.8 | — | /GND | /GND | Same |

### J4

| Carrier pad | Pico physical pin | V1 net | V2 net | Comparison |
|---|---:|---|---|---|
| J4.1 | — | /GPIO15_PWMA | /GPIO15_PWMA | Same |
| J4.2 | — | /GPIO13_AIN2 | /GPIO13_AIN2 | Same |
| J4.3 | — | /GPIO14_AIN1 | /GPIO14_AIN1 | Same |
| J4.4 | — | /GPIO12_STBY | /GPIO12_STBY | Same |
| J4.5 | — | /GPIO7_BIN1 | /GPIO7_BIN1 | Same |
| J4.6 | — | /GPIO6_BIN2 | /GPIO6_BIN2 | Same |
| J4.7 | — | /GPIO8_PWMB | /GPIO8_PWMB | Same |
| J4.8 | — | /GND | /GND | Same |

### J5

| Carrier pad | Pico physical pin | V1 net | V2 net | Comparison |
|---|---:|---|---|---|
| J5.1 | — | /AO1_LEFT_MOTOR | /AO1_LEFT_MOTOR | Same |
| J5.2 | — | /AO2_LEFT_MOTOR | /AO2_LEFT_MOTOR | Same |

### J6

| Carrier pad | Pico physical pin | V1 net | V2 net | Comparison |
|---|---:|---|---|---|
| J6.1 | — | /BO1_RIGHT_MOTOR | /BO1_RIGHT_MOTOR | Same |
| J6.2 | — | /BO2_RIGHT_MOTOR | /BO2_RIGHT_MOTOR | Same |

### J7

| Carrier pad | Pico physical pin | V1 net | V2 net | Comparison |
|---|---:|---|---|---|
| J7.1 | — | /VSYS_VM_3xAA | /VBAT_RAW | Battery before switch |
| J7.2 | — | /GND | /GND | Same |

### J8

| Carrier pad | Pico physical pin | V1 net | V2 net | Comparison |
|---|---:|---|---|---|
| J8.1 | — | /3V3 | /3V3 | Same |
| J8.2 | — | /GPIO16_TRIG | /GPIO16_TRIG | Same |
| J8.3 | — | /GPIO17_ECHO | /GPIO17_ECHO | Same |
| J8.4 | — | /GND | /GND | Same |

Across J1–J8, **63 of 66 pad assignments match** after normalizing unconnected names. The three renamed supply pads are J2.19 (VSYS), J3.1 (VM), and J7.1 (battery positive). Their changed connectivity is intentional.

## Added items in V2

| Item | Connection | Purpose |
|---|---|---|
| SW1.1 | /VBAT_SW | Switched output to J2.19 and J3.1 |
| SW1.2 | /VBAT_RAW | Common terminal connected to J7.1 battery positive |
| SW1.3 | Unconnected | OFF position |
| H1 | No electrical net | Non-plated mechanical mounting hole |

V1: J7.1 → J2.19 and J3.1 directly.

V2 ON (SW1 terminals 1–2 connected): J7.1 → SW1.2 → SW1.1 → J2.19 and J3.1.

V2 OFF (SW1 terminals 2–3 connected): battery positive is disconnected from VSYS/VM. This describes battery-only operation.

## Functional signal mapping (identical in both versions)

| Signal | GPIO | Pico physical pin | Carrier path |
|---|---|---:|---|
| PWMA | GP15 | 20 | J1.20 → J4.1 |
| AIN2 | GP13 | 17 | J1.17 → J4.2 |
| AIN1 | GP14 | 19 | J1.19 → J4.3 |
| STBY | GP12 | 16 | J1.16 → J4.4 |
| BIN1 | GP7 | 10 | J1.10 → J4.5 |
| BIN2 | GP6 | 9 | J1.9 → J4.6 |
| PWMB | GP8 | 11 | J1.11 → J4.7 |
| TRIG | GP16 | 21 | J2.1 → J8.2 |
| ECHO | GP17 | 22 | J2.2 → J8.3 |

These GPIO assignments also match the current repository's `dual_motor_main.py`. The file actually installed on the Pico has not been read.

## Motor outputs (identical)

| Driver output | Carrier path |
|---|---|
| AO1 | J3.4 → J5.1 (left motor) |
| AO2 | J3.5 → J5.2 (left motor) |
| BO1 | J3.7 → J6.1 (right motor) |
| BO2 | J3.6 → J6.2 (right motor) |

Neither motor terminal is a permanent ground. External wire polarity determines physical wheel direction.

## Logic supply and ground (identical)

- Pico physical pin 36 / J2.16 supplies 3.3 V to driver VCC J3.2 and sensor VCC J8.1.
- Carrier GND joins Pico physical pins 3, 8, 13, 18, 23, 28, and 38; driver J3.3, J3.8, and J4.8; sensor J8.4; and battery J7.2.
- Pico physical pin 33 / J2.13 (AGND) is unconnected on both carrier designs. This does not describe ground connections internal to the Pico module.
- J8 has VCC, TRIG, ECHO, GND on pads 1, 2, 3, 4 in both designs. V2's value explicitly names RCWL-1601; V1's generic ultrasonic-header value does not establish which physical sensor was used.

## Relevance to the reported motor symptom

There is no design-level GPIO remapping requiring firmware pin changes from V1 to V2. A motor that moves only when an obstacle is presented still requires checking installed firmware, forward versus reverse operation, battery voltage under load, direction-pin continuity, module contacts, and solder joints. The added switch introduces an additional power-path contact that can be checked for voltage drop under load.

Disconnect the battery and motors before USB programming. On V2 USB can power the shared VSYS/VM net even with SW1 OFF; SW1 is not USB isolation.

