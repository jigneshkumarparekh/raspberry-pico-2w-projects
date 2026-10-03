# V2 pin connections

Connection summary checked against the current v2 PCB pad nets on 2026-10-03.
Physical pin numbers refer to the Pico's actual numbered pins. `J4.6` means
carrier connector J4, pad 6. Carrier socket numbering is not necessarily the
same as the SparkFun breakout's header numbering.

Correction to the earlier conversational summary: GP6, GP7 and GP8 are Pico
physical pins **9, 10 and 11**, respectively—not 29, 30 and 31.

## Pico signal connections

| Pico physical pin | GPIO | Connected to | Carrier pads |
|---:|---|---|---|
| 9 | GP6 | Driver BIN2 | J1.9 → J4.6 |
| 10 | GP7 | Driver BIN1 | J1.10 → J4.5 |
| 11 | GP8 | Driver PWMB | J1.11 → J4.7 |
| 16 | GP12 | Driver STBY | J1.16 → J4.4 |
| 17 | GP13 | Driver AIN2 | J1.17 → J4.2 |
| 19 | GP14 | Driver AIN1 | J1.19 → J4.3 |
| 20 | GP15 | Driver PWMA | J1.20 → J4.1 |
| 21 | GP16 | Sensor TRIG | J2.1 → J8.2 |
| 22 | GP17 | Sensor ECHO | J2.2 → J8.3 |

## Power connections

| Connection | Destination |
|---|---|
| Battery positive, J7.1 | Switch common, SW1.2 |
| Switch output, SW1.1 | Driver VM, J3.1 **and** Pico VSYS, physical pin 39 / J2.19 |
| Pico 3V3 output, physical pin 36 / J2.16 | Driver VCC, J3.2 **and** sensor VCC, J8.1 |
| Battery negative, J7.2 | Common ground |
| Switch SW1.3 | Intentionally unconnected |

Common ground directly wired on the carrier PCB joins:

- Pico physical pins **3, 8, 13, 18, 23, 28 and 38**.
- Driver **J3.3, J3.8 and J4.8**.
- Sensor **J8.4**.
- Battery **J7.2**.

Pico physical pin **33 is AGND (analog ground)**. Its carrier socket pad
**J2.13 is intentionally unconnected** in this PCB, so it is not included in
the carrier ground-net list above. This describes the carrier wiring, not all
ground connections internal to the plugged-in Pico module. Pin 33 remains
listed below as unused by the carrier.

The external isolation diode was omitted at the user's request. Disconnect
the battery before USB programming. USB also energizes motor VM through the
shared VSYS/VM net, even with SW1 OFF; disconnect motors during programming.

## Driver socket connections

| Pad | J3: power/motor side | J4: control side |
|---:|---|---|
| 1 | VM → switched battery | PWMA → GP15 |
| 2 | VCC → Pico 3V3 | AIN2 → GP13 |
| 3 | GND | AIN1 → GP14 |
| 4 | AO1 → left motor J5.1 | STBY → GP12 |
| 5 | AO2 → left motor J5.2 | BIN1 → GP7 |
| 6 | BO2 → right motor J6.2 | BIN2 → GP6 |
| 7 | BO1 → right motor J6.1 | PWMB → GP8 |
| 8 | GND | GND |

Motor terminals have reversing polarity; neither terminal is permanent ground.

## Sensor socket

| J8 pad | Function |
|---:|---|
| 1 | VCC → Pico 3V3 |
| 2 | TRIG → GP16 |
| 3 | ECHO → GP17 |
| 4 | GND |

Sensor: Adafruit 4007 RCWL-1601.

## Intentionally unused Pico physical pins

`1, 2, 4, 5, 6, 7, 12, 14, 15, 24, 25, 26, 27, 29, 30, 31, 32, 33, 34, 35, 37, 40`

## Pico orientation and corrected silkscreen

The four Pico endpoint silkscreen numbers have been corrected against the
wired socket pads. With USB pointing toward the bottom, the top-view
arrangement is:

```text
       Antenna end
     21          20
     40           1
         USB end
```

J1 pads 1–20 correspond to Pico physical pins 1–20; J2 pads 1–20 correspond
to physical pins 21–40. The upper-right endpoint is GP15 (physical pin 20),
and the upper-left endpoint is GP16 (physical pin 21). VSYS (physical pin 39)
is the pad immediately above physical pin 40 at the lower-left. The USB end
is labeled `Pico 2W USB end`; there is no `PICO FRONT END` label.
