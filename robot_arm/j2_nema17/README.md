# J2 module with a NEMA17 motor

A replacement for the J2 module of the [robot arm](../README.md). A NEMA17 stepper with a 19:1 planetary gearbox drives the shoulder directly, without printed gears. The module fits the same J1 hub and the same upper arm, so you can swap it with `j2_module.sc` without changing other printed parts.

**Nothing has been printed yet.** All numbers are from the model, the datasheets or calculation.

| Section | Assembled, motor at the back |
|---|---|
| ![Section through the module: motor, gearbox, coupling, rotor, two bearings and the angle sensor](images/j2_nema17_section.png) | ![Assembled module](images/j2_nema17_module.png) |

## Compared with the ST3215 module

| | ST3215 with 2:1 gears | NEMA17 with 19:1 gearbox |
|---|---|---|
| Torque J2 needs with a 100 g load | 1.58 N·m | 1.58 N·m |
| Margin | about 1.1 | about 1.3 holding at 0.5 A, 2 moving slowly at 0.8 A |
| Length along the J2 axis | 71 mm | 134 mm, the motor sticks out at the back |
| Motor weight | about 60 g | about 600 g |
| Control | servo bus | stepper driver with step and direction signals |
| Angle sensor | optional | required, a stepper does not know its angle at start |

The motor stays inside the footprint of the stand, so the arm does not get wider. Its weight sits on J1 and does not load J2.

## Hardware

| Item | Qty | Where |
|---|---|---|
| NEMA17 gearmotor 17HS19-1684S-PG19: 48 mm motor, Ø36 gearbox 19.2:1, Ø8 shaft with a flat | 1 | the gearbox allows 3 N·m |
| Rigid flange coupling for an 8 mm shaft: flange Ø32 × 3, hub Ø16 × 10, four Ø4 holes | 1 | gearbox shaft to the rotor |
| 6806 bearing, 30 × 42 × 7 | 2 | rotor and output hub |
| 688 bearing, 8 × 16 × 5 | 1 | sensor gear |
| AS5600 board, 23 × 23, with a diametric magnet Ø6 × 2.5 | 1 | angle sensor |
| Stepper driver, for example a TMC2209 | 1 | the stand has no place for it yet |
| M3 × 8 screw | 4 | gearbox to the housing, check the depth of the threads in the gearbox |
| M3 × 20 socket head screw and M3 nut | 4 | rotor to the coupling, the nuts sit in the sensor ring gear |
| M4 × 16 socket head screw | 4 | output hub to the rotor |
| M4 brass insert, 8.1 mm long, for a Ø5.6 hole | 4 | rotor |
| M3 × 10 countersunk screw | 4 | front ring |
| M3 × 8 screw | 2 | sensor bracket, from outside the column |
| M3 × 6 screw | 4 | AS5600 board |
| M3 brass insert, 5.7 mm long, for a Ø4 hole | 6 | 4 for the front ring, 2 in the sensor bracket |
| M3 brass insert, 4 mm long, for a Ø4 hole | 8 | 4 in the output hub, 4 for the AS5600 board |
| M3 × 8 screw | 4 | column to the J1 hub, same as in the old module |

## Printed parts

PETG, mass at 100% infill without supports, 211 g in total.

| Part | Size, mm | Mass, g | Lies on | Supports |
|---|---|---|---|---|
| J2 housing NEMA17 | 67.4 × 52 × 142 | 141 | the open end of the column | under the barrel and inside it, in the sensor opening |
| J2 output hub, same as in `j2_module.sc` | Ø52 × 23.8 | 31 | the end of the spigot | under the flange |
| Rotor | Ø34 × 19.9 | 18 | the face with the four screw wells | no |
| Bearing spacer | Ø41.9 × 13 | 5 | either face | no |
| Sensor bracket | 45.6 × 23 × 9 | 5 | the flat side without the posts | no |
| Front ring | 52 × 52 × 4.1 | 5 | the outer face | no |
| Sensor gear, 34 teeth | Ø36 × 10.1 | 4 | the flat side | no |
| Sensor ring gear, 34 teeth | Ø36 × 4.5 | 3 | the side without the nut pockets | no |

The need for supports was judged by eye, not in a slicer.

## Assembly

1. Press in all the inserts and glue the magnet into the sensor gear.
2. Slide the gearbox into the barrel from the back and fix it with four M3 × 8 screws from the front.
3. Outside the housing, put together the rotor, the inner 6806, the coupling and the sensor ring gear with its nuts. Leave the four M3 × 20 screws slightly loose.
4. Push this unit onto the gearbox shaft from the front. Turn the shaft until a set screw of the coupling is under the hole on top of the barrel, and tighten it. Do the same with the others. Use thread locker.
5. Fit the bearing spacer, the front 6806 and the front ring.
6. **Tighten the four M3 × 20 screws last, through the wells in the rotor.** This way the coupling lines up with the bearings and the shaft does not bind.
7. Turn the rotor by hand or slowly with the motor. It must run evenly.
8. Fit the output hub and tighten the four M4 × 16 screws.
9. Put the board and the sensor gear on the bracket, slide it into the column from below and start the two side screws. Move the bracket up until the gears mesh with a little play, then tighten.
10. Lead the motor wires into the column through the hole at the back, put the column on the J1 hub and fit four M3 × 8 screws.

## Motor current and heat

The datasheet gives a temperature rise of up to 80 °C at the full 1.68 A. PETG gets soft at about 70 °C, so do not run the motor at its full current.

| | Current, RMS | Torque at J2 | Heat in the motor |
|---|---|---|---|
| Moving slowly | 0.8 A | about 3.3 N·m | about 2 W |
| Holding | 0.5 A | about 2.0 N·m | about 0.8 W |

These are starting values from calculation. Above 3 N·m you exceed the rating of the gearbox, so do not raise the current. Check the temperature of the gearbox after half an hour of holding the stretched arm.

At 300 rpm of the motor J2 turns at about 94° per second.

## Control

- The driver needs step, direction and enable signals. Check that the ESP32 board has free pins for them and for the I²C bus of the sensor.
- Power the driver from its own fuse, after the emergency stop relay. The arm falls when the power is cut, as with the servos.
- The sensor gears have a 1:1 ratio, so the sensor shows the angle of J2 directly, but it turns in the opposite direction.
- J2 turns with the motor. In the ST3215 module the gears reverse the direction.

## Room for the arm

| Check in the model | Result |
|---|---|
| Parts inside the module, J2 at 7 angles from −150° to 150° | no contact |
| J2 with the elbow folded to 3° | clear from 5° forward to 150° back, as with the old module, but only 0.45 mm to the gripper at 5° |
| J4 from −170° to 170° in steps of 20°, J3 at 34° and 282°, J2 at 0° | clear, at least 6 mm |

The arm was checked with a simple shape of the upper arm and a straight wrist. Set the software limits a few degrees inside these angles.

## Measure before printing

| Parameter | In the model | Why |
|---|---|---|
| `cpl_pcd` | 24 mm | bolt circle of the coupling, some sellers have 26 mm |
| `gb_len` | 36.8 mm | gearbox length, 35 to 36.8 mm depending on the seller |
| `enc_pitch` | 16 mm | hole spacing of the AS5600 board, a guess |

Some walls are thin: about 0.9 mm around the nut pockets of the sensor ring gear and 1.1 mm at the bearing lip of the sensor bracket. Print these two parts with a 0.4 mm nozzle and 100% infill. They carry almost no load.

The gearbox has up to 1° of play. At the flange, with the arm stretched, this is about 5 mm. When the arm is loaded by its own weight the play stays on one side, so it shows mostly near the vertical position.
