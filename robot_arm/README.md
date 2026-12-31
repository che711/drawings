# Robot arm

A 6-axis desktop robot arm with the proportions of the uFactory Lite 6 at scale 0.6. Every joint is built the same way: an elbow housing, a servo that slides in from below, two thin bearings and an output hub that carries the next link.

**Work in progress.** The joints, the 2:1 gear stage of J2, the wrist, both arm links, the gripper, two versions of the base and a box for the electronics are designed. Nothing has been printed yet.

| Joint module, J1 and J3 | Wrist module, J4–J6 |
|---|---|
| ![Section through the J1 and J3 joint with the ST3215 servo](images/joint_section.png) | ![Section through the wrist joint with the HLS3915M servo](images/wrist_section.png) |

## Files

| File | What it is |
|---|---|
| `joint_module.sc` | joint for J1 and J3 with the ST3215 servo |
| `j2_module.sc` | joint for J2: ST3215 servo, 2:1 gears and a place for an angle sensor |
| `wrist_module.sc` | joint for J4, J5 and J6 with the HLS3915M servo |
| `wrist_assembly.sc` | three wrist modules and the J5 offset link |
| `upper_arm_link.sc` | upper arm, the link from J2 to J3, with a removable cover |
| `forearm_link.sc` | forearm, the link from J3 to J4 |
| `gripper.sc` | gripper with two parallel fingers and the HLS3915M servo |
| `base_stand.sc` | stand that holds J1 and the electronics, and two table clamps |
| `round_base.sc` | round base with five legs, holds only J1 |
| `control_box.sc` | box for the electronics, stands next to the round base |
| `elbow_folding_study.sc` | collision check of the arm on the stand, not for printing |
| `round_base_study.sc` | collision check of the arm on the round base, not for printing |
| `gripper_arm_study.sc` | the same check with the real gripper, not for printing |
| [`SPECIFICATION.md`](SPECIFICATION.md) | what the finished arm must do and how to check it, draft |
| `robot_arm_description.pdf` | illustrated description of the arm, the wiring and the assembly |
| `robot_arm_description_ru.pdf` | the same in Russian |
| [`docs_src/`](docs_src/README.md) | scripts and pictures the two PDFs are built from |

## Overall dimensions

![The arm on the round base folded, stretched up and stretched forward, with dimensions](images/dimensions.png)

Width × depth × height in mm. Folded means the elbow at 5° and the upper arm vertical. J6 is at 90°, so the gripper opens in the plane of the side view.

| Pose | On the round base | On the stand | Without the gripper |
|---|---|---|---|
| Folded | 346 × 330 × 356 | 228 × 228 × 356 | the same |
| Stretched up | 346 × 330 × 576 | 228 × 228 × 576 | 500 high |
| Stretched forward | 346 × 546 × 296 | 228 × 480 × 296 | 75 shorter, 282 high |

The sizes include the [gripper](#gripper-1). It is up to 67 mm wide, so the height of the arm stretched forward depends on J6: 296 mm at 90°, from 284 to 301 mm at other angles. The folded arm turns around J1 inside a circle of Ø220 and does not stick out beyond either base. The two table clamps make the stand 268 mm wide. The control box, 170 × 120 mm, stands next to the round base and is not included.

Keep 380 mm around the J1 axis free, and 590 mm above the table. This is the farthest the tip of the gripper can reach, with the elbow slightly bent.

## Hardware

Quantities are for the whole arm. The screws and inserts of the gripper are in [their own table](#gripper).

### Servos and bearings

| Item | Qty | Where |
|---|---|---|
| Feetech ST3215, 12 V version (ST-3215-C018, 1:345) | 3 | J1–J3 |
| Metal horn for the ST3215, 25T, Ø20, four M3 holes on a Ø14 circle | 3 | J1–J3, not always sold with the servo |
| Feetech HLS3915M, 12 V (HL-3915-C001) | 4 | J4–J6 and the gripper |
| 6806 bearing, 30 × 42 × 7 | 6 | two in each of J1–J3 |
| 6705 bearing, 25 × 32 × 4 | 7 | two in each of J4–J6, one on the pinion of J2 |

The ST3215 is also sold in 7.4 V versions that look the same. Check the voltage before you order.

### Screws and inserts

| Item | Qty | Where |
|---|---|---|
| M3 × 6 pan or button head screw, head up to Ø6 and 2.5 mm high | 3 | centre of the ST3215 horn, one per servo. The head sits in a 3 mm deep recess of the hub or the pinion |
| M3 × 8 screw, head up to Ø6 | 8 | output hub to the ST3215 horn, 4 each in J1 and J3 |
| 2.0 × 6 self-tapping screw for plastic, head up to Ø4.2 | 12 | ST3215 case to the housing, 4 per joint. 4 mm of the housing is under the head, so 2 mm goes into the case |
| M2 × 6 screw, head up to Ø4 | 18 | J4–J6, 6 per joint: 4 in the output flange, 2 in the servo case next to the shaft |
| M2 × 8 screw, head up to Ø4 | 6 | J4–J6, 2 per joint, in the far end of the servo case |
| M3 brass heat-set insert, 4 mm long, for a Ø4 hole | 40 | 4 in each of the six output hubs, 4 in the J5 offset link, 4 in the forearm, 8 in the upper arm: 4 for J3 and 4 for the cover |
| M3 × 8 screw, head up to Ø6 | 20 | link joints on the Ø52 tube: 4 each in the J2 housing, the upper arm, the J3 housing and the forearm. 4 more in the cover of the upper arm |
| M3 × 6 screw | 16 | link joints on the Ø40 tube, 4 in each J4–J6 housing and 4 in the J5 offset link |

The lengths of the link screws are calculated from the wall thickness and the insert depth. On the Ø40 tube use M3 × 6 only, because a longer screw sticks out into the cable space.

The M3 × 8 screws of the horn in J1 and J3 sit at the bottom of 29 mm deep wells, so you need a long driver.

### J2 gear stage

| Item | Qty | Where |
|---|---|---|
| M3 × 16 socket head screw | 4 | pinion to the ST3215 horn |
| M4 brass insert, 8.1 mm long, for a Ø5.6 hole | 4 | wheel |
| M4 × 16 socket head screw | 4 | output hub to the wheel |
| M3 brass insert, 5.7 mm long, for a Ø4 hole | 12 | 6 in the gear case, 2 for the sensor cap, 4 in the sensor plate |
| M3 × 10 countersunk screw | 6 | gear cover |
| M3 × 12 screw, head up to Ø6 | 2 | sensor cap and sensor plate |
| M3 × 6 screw | 4 | AS5600 board, only with the sensor |
| AS5600 board, 23 × 23, with a diametric magnet Ø6 × 2.5 | 1 | optional, true angle of J2 |

The bearings, the M3 × 6 horn screw and the 2.0 × 6 case screws of J2 are counted in the tables above.

### Gripper

| Item | Qty | Where |
|---|---|---|
| M3 × 6 screw | 4 | gripper body to the J6 hub |
| M2 × 6 screw, head up to Ø4 | 8 | 4 in the servo case, 4 from the pinion to the output flange |
| M3 × 16 countersunk screw | 2 | front plate and tray to the body |
| M3 × 8 countersunk screw | 2 | front plate to the tray |
| M3 × 6 button head screw | 2 | fingers to the racks |
| M3 brass heat-set insert, 4 mm long, for a Ø4 hole | 6 | 2 each in the body and the tray, 1 in each rack |

### Stand

| Item | Qty | Where |
|---|---|---|
| Steel plate 150 × 150 × 8, 1.4 kg | 1 | ballast |
| Rubber foot Ø20 × 5 with a screw hole | 4 | corner feet |
| M5 brass insert, 9.5 mm long, for a Ø6.4 hole | 4 | corners of the body, from below |
| M5 × 16 button head screw | 4 | ballast tray and corner feet to the body |
| M4 brass insert, 8.1 mm long, for a Ø5.6 hole | 8 | 6 for the lids, 2 for the J1 strap |
| M4 × 10 countersunk screw | 6 | lids |
| M4 × 16 socket head screw | 2 | J1 strap |
| M3 brass insert, 5.7 mm long, for a Ø4 hole | 18 | 10 for the board trays, 6 for the rear panel, 2 for the lids |
| M3 × 8 screw | 16 | 10 in the board trays, 6 in the rear panel |
| M3 × 8 countersunk screw | 2 | rear edge of the lids |
| M2.5 × 10 screw and nut | 8 | boards to their trays, the holes in the boards are too small for M3 |
| M2.5 × 8 screw and nut | 2 | XT60 socket |
| M5 × 12 screw and nut | 1 | relay |
| M6 brass insert, 12.7 mm long, for a Ø8 hole | 2 | table clamps |
| M6 × 60 hex bolt | 2 | clamp screws |
| M6 × 25 screw | 2 | keep the clamps in the corner feet |
| M3 × 16 screw and nut | 4 | 40 mm fan, only with a Raspberry Pi |

The corner feet also have Ø6.6 holes at ±100 mm for M6 bolts straight into the table.

### Round base

The round base and the control box together replace the stand.

| Item | Qty | Where |
|---|---|---|
| M4 brass insert, 8.1 mm long, for a Ø5.6 hole | 4 | posts for the cover |
| M4 × 12 socket head screw | 4 | cover, they also clamp J1 |
| M3 brass insert, 5.7 mm long, for a Ø4 hole | 5 | one in each leg |
| M3 × 8 button head screw, head up to Ø6 and 2.5 mm high | 5 | legs to the base, from below |
| Stick-on rubber foot Ø12 × 3 | 5 | leg tips |
| M16 × 1.5 cable gland for a Ø5–10 cable | 1 | side of the base, for the cable to the control box |
| Small microcontroller board, 21 × 17.8, for example Seeed XIAO | 1 | optional, reads the angle sensor of J2 |

### Control box

| Item | Qty | Where |
|---|---|---|
| M3 brass insert, 5.7 mm long, for a Ø4 hole | 4 | corners of the housing |
| M3 × 12 pan or button head screw, head up to Ø6 | 4 | base plate to the housing, from below |
| M2.5 × 10 screw and nut | 8 | ESP32 board and Raspberry Pi, 4 each |
| M5 × 10 countersunk screw and nut | 1 | relay |
| M2.5 × 8 screw and nut | 2 | XT60 socket |
| M3 × 16 screw and nut | 4 | 40 mm fan, only with a Raspberry Pi |
| Cable tie, up to 4 mm wide | 7 | fuses, 5 V converter and wires |
| Stick-on rubber foot Ø12 × 3 | 4 | under the base plate |
| Weipu SP2112/S7 socket | 1 | rear wall, 7 female contacts |
| Weipu SP2110/P7 plug for a 7–12 mm cable | 1 | on the cable from the base |
| LiYY cable 8 × 0.75 mm², Ø8.3 | about 1 m | from the base to the box |

### Electronics

| Item | Qty | Notes |
|---|---|---|
| 12 V 8.5 A adapter, for example Mean Well GST120A12 | 1 | stays outside the stand or the box. Its plug has to be replaced with an XT60 |
| Waveshare Servo Driver with ESP32, 65 × 30 | 1 | works from a computer over USB or on its own |
| Automotive relay, 12 V 30 A, 28 × 28 × 25 | 1 | cuts the power of the servos |
| Emergency stop button, normally closed, for a Ø22 hole | 2 | one on the body, one on a cable |
| XT60 panel socket, round 12 V 20 A switch, GX12 2-pin socket | 1 each | rear panel of the stand, rear wall of the control box |
| Fuses with holders | 4 | 5 A for J1–J3, 3 A for J4–J6 and the gripper, 3 A for the Raspberry Pi, 1 A for the ESP32 board |
| Raspberry Pi 5, 5 V 5 A converter (Pololu D36V50F5), 40 × 40 × 10 fan for 12 V | 1 each | optional, the space is reserved |

- **Servo power does not go through the ESP32 board.** The board is limited to 5 A, and one chain through all the servos would overload the small connectors. J1–J3 and J4–J6 with the gripper get separate fused wires. Each wrist servo needs its own tap from the power wire. Take only data and ground from the board.
- **Emergency stop.** Both buttons are in series in the coil circuit of the relay. Without the remote button, put a plug with a jumper into the GX12 socket, otherwise the servos stay off. The arm falls when the power is cut.
- **Raspberry Pi.** In the stand its power and HDMI connectors face the side wall, so it is powered through the pin header. In the control box they face the middle, and a USB-C plug fits.

### Cables

The ST3215 has a 5264-3P connector and the HLS3915M has a PH1.25-3P, so the bus needs an adapter cable between J3 and J4. The HLS3915M specification shows one in the box.

## Printed parts

All parts are PETG. The J2 gears, housing and cover can also be PETG-CF, see [Material](#material). Mass is for one piece in PETG at 100% infill without supports.

| Part | Qty | Size, mm | Mass, g |
|---|---|---|---|
| J1 and J3 housing | 2 | 67.5 × 52 × 76 | 72 |
| J1 and J3 bearing spacer | 2 | Ø42 × 4 | 1.3 |
| J1 and J3 output hub | 2 | Ø52 × 35.9 | 43 |
| J2 housing | 1 | 63.4 × 62 × 148.7 | 128 |
| J2 gear cover | 1 | 91.7 × 62 × 7.5 | 13 |
| J2 pinion, 17 teeth | 1 | Ø28.5 × 22.4 | 12 |
| J2 wheel, 34 teeth | 1 | Ø54 × 31 | 47 |
| J2 output hub | 1 | Ø52 × 23.8 | 31 |
| J2 sensor plate | 1 | Ø38.2 × 12.3 | 6 |
| J2 sensor cap | 1 | Ø39.6 × 11 | 12 |
| J4–J6 housing | 3 | 51.3 × 40 × 53.5 | 18 |
| J4–J6 bearing spacer | 3 | Ø32 × 4 | 0.6 |
| J4–J6 output hub | 3 | Ø40 × 28.8 | 10 |
| J5 offset link | 1 | 107.3 × 40 × 77.3 | 39 |
| Upper arm link | 1 | 59 × 52 × 105.1 | 58 |
| Upper arm cover | 1 | 14 × 46.1 × 80.9 | 16 |
| Forearm link | 1 | 59 × 52.7 × 52 | 35 |
| Gripper body | 1 | 51.5 × 40 × 35.1 | 12 |
| Gripper tray | 1 | 66.6 × 43.8 × 8.3 | 9 |
| Gripper front plate | 1 | 66.6 × 43.8 × 2.2 | 6 |
| Gripper pinion, 22 teeth | 1 | Ø24 × 6 | 2 |
| Gripper rack | 2 | 34.1 × 9.9 × 10.2 | 2.6 |
| Finger | 2 | 10.8 × 29.4 × 29.7 | 4 |
| Stand body | 1 | 172 × 172 × 61 | 288 |
| Ballast tray | 1 | 172 × 172 × 11 | 154 |
| Corner foot | 4 | 60 × 60 × 11 | 37 |
| Lid, left and right | 1 each | 172 × 86 × 9 | 52 |
| Rear panel | 1 | 172 × 63.5 × 13.5 | 37 |
| J1 strap | 1 | 79 × 29.6 × 15 | 21 |
| Raspberry Pi tray | 1 | 105 × 55.8 × 7.5 | 14 |
| ESP32 tray | 1 | 85 × 31 × 7.5 | 7 |
| Power tray | 1 | 52 × 46 × 2.5 | 7 |
| Clamp frame | 2 | 102 × 46 × 24 | 75 |
| Clamp pad | 2 | Ø22 × 8 | 4 |
| Clamp knob | 2 | Ø33 × 12 | 12 |

For the round base, instead of the stand parts:

| Part | Qty | Size, mm | Mass, g |
|---|---|---|---|
| Base body | 1 | 166 × 172 × 65.6 | 359 |
| Base cover | 1 | Ø124 × 13 | 98 |
| Leg | 5 | 117.5 × 34 × 36.5 | 84 |
| Control box housing | 1 | 170 × 120 × 64 | 199 |
| Control box base plate | 1 | 170 × 120 × 10 | 124 |
| Control box seam ring | 1 | 170 × 120 × 3 | 7 |
| Emergency stop plate | 1 | Ø50 × 1.5 | 3 |

The arm without the gripper is about 715 g, the stand with both clamps is about 960 g, the round base with its legs is about 880 g, the empty control box is about 330 g. The J5 offset link needs supports, also inside the tube.

Print the forearm standing on the open end of the J3 socket, with the dome up. It needs supports inside the dome, under the wall inside the socket and under the lower half of the J4 spigot. The supports inside come out through the Ø46 socket.

Print the upper arm standing on the open end of the J2 socket. It needs supports under the tube and the J3 spigot, and inside the spigot and the short tube above the cover opening. Print the cover on its flat edge, with supports inside the arch.

The sockets and the spigots of both links have only 0.1 mm of clearance per side, so turn on elephant foot compensation and clean the spigots after printing.

The stand parts print without supports:

| Part | Lies on |
|---|---|
| Stand body, ballast tray, board trays | the bottom face, as assembled |
| Corner feet, lids | the top face |
| Rear panel | the outer face |
| J1 strap | the 79 × 29.6 side |
| Clamp frame | the side of the C shape |
| Clamp pad, clamp knob | a flat face |

The body and the tray leave only 4 mm on each side of a 180 × 180 bed, so a brim can be 3 mm wide at most.

## J2 gear stage

| Section, output on the left | Without the cover and the output hub |
|---|---|
| ![Section through the J2 module: servo, pinion, wheel, bearings and the angle sensor](images/j2_section.png) | ![Open gear case with the pinion and the wheel](images/j2_module_open.png) |

J2 needs about 16.1 kg·cm and one ST3215 is rated for 10 kg·cm. The gears double the torque, so the margin is about 11% after the losses. J2 turns at half the speed of the servo and in the opposite direction.

| Gears | |
|---|---|
| Module, pressure angle | 1.5, 20° |
| Teeth | 17 and 34 |
| Distance between the axes | 38.25 mm |
| Working width of the teeth | 12.6 mm |
| Play between the teeth | 0.15 mm, parameter `backlash` |
| Bending stress in the teeth | about 12 MPa at the working load, 40 MPa when the servo stalls, by calculation |

The housing replaces the old shoulder riser: it stands directly on the J1 hub, and the J2 axis stays 210 mm above the table.

There is also a replacement [J2 module with a NEMA17 motor](j2_nema17/). It fits the same J1 hub and upper arm and has more torque in reserve, but it needs a stepper driver.

### Material

The model is the same for PETG and PETG-CF. Only the play may need tuning:

1. Print the pinion and the wheel, and fit them in the housing.
2. If the gears bind at any point of the turn, raise `backlash` by 0.05 mm. If the arm rocks, lower it. At 300 mm from the axis, 0.15 mm of play is about 2 mm of movement.
3. Print both gears again.

PETG-CF is stiffer than PETG, but weaker between the layers than along them. Print the gears flat, as listed below, so that the teeth bend along the layers. PETG-CF wears a brass nozzle, so use a hardened one. Grease the teeth with a grease that is safe for plastic. The wear of the teeth has not been tested in either material.

### Printing

| Part | Lies on | Supports |
|---|---|---|
| J2 housing | the open end of the column | in the gear case, the bearing seat and the sensor opening |
| Gear cover | the outer face | no |
| Pinion | the end with the four screw wells | no |
| Wheel | the face with the slot | no |
| Output hub | the end of the spigot | under the flange |
| Sensor plate, sensor cap | the flat face | no |

### Assembly

1. Press in all the inserts. Glue the magnet into the end of the wheel shaft.
2. Fix the horn to the servo with the M3 × 6 centre screw. Slide the servo with the horn into the column from below and start the four case screws, but do not tighten them.
3. Put the pinion on the horn from the front and tighten the four M3 × 16 screws.
4. Press the inner 6806 bearing into the housing, then slide in the wheel.
5. Press the other 6806 and the 6705 into the cover. Fit the cover and tighten the six countersunk screws.
6. Turn the gears a few times by hand, then tighten the case screws of the servo. This way the servo lines up with the pinion bearing.
7. Fit the output hub, with its key in the slot of the wheel, and tighten the four M4 × 16 screws.
8. Fit the sensor plate and the sensor cap. Without the sensor they only close the opening.

### Angle sensor

J2 turns up to about 125° each way, so the servo turns up to 250° each way, more than one full turn in total. We found no confirmation that the ST3215 remembers full turns without power. Without a sensor, always switch the arm off in the same position. With the AS5600 on the J2 axis the software reads the true angle at start.

The model leaves 1.5 mm between the magnet and the chip. The chip must sit within 0.25 mm of the axis. The wires go down through the hole next to the board into the column.

## Upper arm

| Closed, the side with the cable windows | Without the cover |
|---|---|
| ![Upper arm with two cable windows and the cover on the left](images/upper_arm.png) | ![Upper arm without the cover: screw bosses, locating lips and the J2 socket](images/upper_arm_open.png) |

The upper arm is a Ø52 tube with a dome, like the joint housings. It sets the J2 and J3 axes 120.1 mm apart. The cover takes up most of the outer side, so you can lay and tie the cables with the arm in place.

### Cables

The cable loops outside J2 and J3, on the back of the arm, away from the side where the forearm folds.

| Loop | From | To | Free length |
|---|---|---|---|
| J2 | tie slots of the J2 housing | lower window of the upper arm | about 145 mm |
| J3 | tie slots above the upper window | window of the J4 housing | about 170 mm |

The lower window is close to the J2 axis, which keeps the loop short. Both windows are 12 × 14 mm and pass a plug up to 9 × 7 mm.

The lengths are calculated for the full travel of J2 and J3 and have not been tried with a real cable. Turn both joints by hand from end to end before you cut the cables.

### Assembly

1. Press in the eight inserts: four in the J3 spigot, four behind the cover.
2. Put the arm on the J2 output hub and tighten four M3 × 8 screws. A driver up to Ø7 still reaches the M4 screws of the hub through the open cover.
3. Lead the cable in through the lower window and tie it to the slots next to it.
4. Lead the cable of the J3 servo down through the spigot. Lead the wrist cables out through the upper window and tie them above it.
5. Put the J3 housing on the spigot and tighten four M3 × 8 screws.
6. Turn J2 and J3 by hand from end to end, then close the cover with four M3 × 8 screws.

## Base stand

| Assembled, with the table clamps | Without the lids and the J1 strap |
|---|---|
| ![Base stand with two table clamps](images/base_stand.png) | ![Inside of the base stand: J1 module, boards, relay and emergency stop](images/base_stand_open.png) |

J1 lies inside the stand, so the arm can fold fully at any angle of J1. The top of the stand is 79 mm above the table and the J2 axis is 210 mm above it.

### Assembly

1. Press in all the inserts. Press the M2.5 nuts into the trays from below and hold them with a drop of glue.
2. Put the steel plate into the tray, set the four corner feet and the body on it, and tighten the four M5 screws from below.
3. Screw in the three trays without the boards. The ports of the Raspberry Pi and the emergency stop button would cover some of these screws.
4. Fit the boards, the relay, the fuses and the emergency stop button.
5. Assemble J1 completely outside the stand. Pull its cable through the opening under the tube, lower J1 into the saddle and tighten the strap.
6. Fit the rear panel, then the assembled J2 module on the J1 hub.
7. Leave about 120 mm of free cable between the slot in the lids and the tie slots of the J2 housing. This is the loop for ±170° of J1.
8. Fit the lids. They come off without removing the arm.

To service J1, take off the lids and the strap and lift J1 out together with the arm.

### Stability

The stand weighs about 2.2 kg with solid parts and without the electronics. The stretched arm with 100 g of load would need twice its torque to tip the stand. With lighter infill this margin drops to about 1.9. This is a static estimate, so use the clamps or bolts for fast moves. The clamps fit table tops up to 45 mm thick.

### Heat

| Inside the stand | Heat | Air above room temperature |
|---|---|---|
| no Raspberry Pi | 4 W | 10 °C |
| Raspberry Pi, normal use | 10 W | 23 °C |
| Raspberry Pi, full load | 18 W | 38 °C, with the fan 14 °C |

These are estimates. PETG gets soft at about 70 °C, so fit the 40 mm fan to the grille in the rear panel together with the Raspberry Pi.

### Room for the arm

All angles are for a straight wrist, with the gripper as a Ø56 × 75 cylinder.

| Motion | Result |
|---|---|
| J1 ±170°, elbow folded to 3° | clear, 7 mm to the lids |
| J2, elbow folded to 3° | 5° forward, 150° back. The gripper touches the J1 housing at 5.05°, the J3 housing and the forearm touch the lid at 151° |
| J2, straight arm | touches the table before the stand, by calculation |
| J3, vertical upper arm | the stand does not limit it |

There is almost no gap left at 5° and 150°, so set the software limits a few degrees inside them. A bent wrist can also reach the stand and needs its own limits.

## Round base

| The arm on the round base | Without the cover |
|---|---|
| ![Robot arm on a round base with five legs](images/round_base.png) | ![Inside of the round base: J1 module in its saddle and four posts for the cover](images/round_base_open.png) |

This base can be used instead of the stand. It holds only J1. The boards, the relay, the fuses and the emergency stop are in the [control box](#control-box-1) next to the arm. The height is the same as on the stand: the cover is 79 mm and the J2 axis 210 mm above the table.

The legs have the same shape as in `../robot_arm_8servo`, but end 180 mm from the centre instead of 225 mm. One of the gaps between them faces forward.

### Assembly

1. Press in all the inserts: four in the posts, one in the tenon of each leg.
2. Push the legs into their sockets and tighten one M3 × 8 screw in each from below. Stick on the rubber feet.
3. Fit the cable gland, pull the cable of the control box through it and tighten the gland.
4. With the angle sensor: program the small board, put it into the pocket on the floor with the USB socket at the notch, and hold it with a drop of hot glue.
5. Assemble J1 outside the base and lower it into the saddle, with the open end of the tube at the back.
6. Lead the cables of the arm through the slot in the cover. Leave about 150 mm free between the slot and the tie slots of the J2 housing. This is the loop for ±170° of J1.
7. Put the cover over the J1 hub and tighten four M4 × 12 screws. A gap of 0.4 mm under the cover is normal: the cover has to press on J1, not on the wall.
8. Fit the J2 module on the J1 hub.

The cover cannot come off while J2 is on the hub, so check the wiring of J1 before step 8.

### Cable to the box

The cable is fixed in the base with the gland and has a plug on the box end.

| Contact | Wire |
|---|---|
| 1 | 12 V for J1–J3, behind the 5 A fuse |
| 2 | 12 V for J4–J6 and the gripper, behind the 3 A fuse |
| 3, 4 | ground |
| 5 | servo data |
| 6 | 5 V for the sensor board, from the H1 header of the ESP32 board |
| 7 | spare |

The contacts are rated for 15 A. The socket on the box has female contacts, because that side stays live when the cable is unplugged. A 1 m cable loses about 0.25 V at the full current of both fuses. The eighth wire is not used.

Do not replace the connector with a GX16. With 7 contacts it is rated for only about 4 A each, and its clamp is too narrow for this cable.

### Angle sensor of J2

I²C is meant for short wires, so the AS5600 is not connected to the box directly. The small board in the base reads it over about 0.4 m of wire and answers on the servo bus with its own ID, like one more servo.

**This has not been tested and the firmware is not written.** First check on the bench that the board and the servos can share the data line. The ESP32 board pulls it up to 3.3 V.

If this does not work, switch the AS5600 to its PWM output and use the spare wire. It has to be soldered to a free pin of the ESP32 module. The PWM setting can be made permanent only once per chip.

### Stability

There is no steel plate. The stretched arm with the gripper and 100 g of load would need about 1.8 times its torque to tip the base, about 1.6 times with lighter infill. This is a static estimate in the weakest direction, between two legs. Legs of 225 mm would give 2.5 and 2.1, but they take up most of the area where the arm can pick things up.

### Room for the arm

This check used the real gripper, with the fingers open where they are in the way. The legs repeat every 72°, so the turns of J1 were checked over one such sector.

| Pose | Result |
|---|---|
| Elbow folded to 5°, any angle of J1 and J6 | clear, 5 mm to the J2 housing |
| Elbow folded to 3° | **the tray hits the J2 housing** when J6 is at 46–70° or 110–134°, clear at 0° and 90° |
| Elbow folded to 5°, J2 forward | the fingers touch the cover at 10°, use up to 8° |
| Elbow folded to 5°, J2 back | the forearm touches the cover at 151°, use up to 148° |
| Straight arm, 20° below horizontal | clear |
| Gripper straight down at the table, 212–245 mm from the J1 axis | clear at any angle of J1 |
| Gripper straight down at the table, 180 mm | only between the legs, 47° free in each gap |
| Gripper straight down at the table, 150 mm | only between the legs, 40° free in each gap |

Set the lower limit of J3 to 5° in software.

With the gripper pointing straight down the arm reaches the table up to about 245 mm from the J1 axis. Closer than 210 mm keep it away from the legs in software.

### Printing

| Part | Lies on | Supports |
|---|---|---|
| Base body | the bottom, as assembled | no, the leg sockets are bridges 21 mm wide |
| Base cover | the top face | no |
| Leg | the flat underside | under the tenon |

Print one leg and try it in its socket first. The clearance is 0.2 mm per side.

## Control box

| Rear side | Without the housing |
|---|---|
| ![Control box with the arm socket, the 12 V input, the switch and the remote stop socket](images/control_box.png) | ![Inside of the control box: Raspberry Pi, ESP32 board, relay, fuses and converter](images/control_box_open.png) |

The box is 170 × 120 mm and 74 mm high, 102 mm with the emergency stop button in the middle of the top. All connectors are in the rear wall. Seen from behind, from left to right:

| Connector | For |
|---|---|
| GX12, 2 pins | remote stop button |
| Round switch | 12 V power |
| XT60 | 12 V input |
| Weipu SP21, 7 pins | cable to the arm |

The notch at the bottom edge is for the USB-C port of the ESP32 board. Next to it the wall is only 0.8 mm thick: cut this window out if you fit a Raspberry Pi and need its network port and one pair of USB ports. The other pair is behind the rounded corner.

### Assembly

1. Press the four inserts into the housing. Press the M2.5 nuts into the base plate from below and hold them with a drop of glue.
2. Screw the boards to the base plate. Fix the relay with the countersunk screw from below and the nut on top. Tie down the fuses and the converter.
3. Fit the connectors, the switch and the fan in the housing. Put the yellow plate under the emergency stop button and tighten its nut.
4. Connect the wires. Leave them long enough to lay the housing next to the base plate.
5. Put the ring on the base plate and the housing on the ring. Tighten four M3 × 12 screws from below and stick on the rubber feet.

### Heat

The box is smaller than the stand, so expect about 30% more warming than in the [table for the stand](#heat). This is a rough estimate. Always fit the fan together with the Raspberry Pi.

### Printing

| Part | Lies on | Supports |
|---|---|---|
| Housing | the top face | no |
| Base plate | the bottom, as assembled | no |
| Seam ring, emergency stop plate | a flat face | no |

The housing and the base plate leave 5 mm on each side of a 180 × 180 bed, so a brim can be 4 mm wide at most.

## Gripper

| Fingers partly open | Without the front plate and the fingers |
|---|---|
| ![Gripper with two orange fingers on a blue front plate](images/gripper.png) | ![Inside of the gripper: the pinion between two racks](images/gripper_open.png) |

The pinion sits on the servo and moves two racks in opposite directions, so the fingers open and close together and stay parallel. The mechanism comes from `../robot_arm_8servo`. The body, the teeth and the fingers are new.

| Property | Value |
|---|---|
| Length from the J6 hub to the finger tips | 75 mm |
| Opening | 0 to 41 mm, 107° of the servo |
| Fingers | 18 mm wide, 26 mm free above the feet |
| Teeth | module 1, 22 on the pinion |
| Mass | 79 g with the servo, about 89 g with screws and inserts |
| Force of each finger | about 20 N at the rated torque of the servo, by calculation and without friction |

The mass of the screws is an estimate. At 89 g J2 needs about 16.4 kg·cm, which leaves a margin of about 9%.

**Limit the servo current in software.** At full torque the servo can crush the object or break a printed tooth.

### Assembly

1. Press the inserts into the body, the tray and the racks.
2. Slide the servo into the body from the tray side and fix it with four M2 × 6 screws through the socket.
3. Screw the body to the J6 hub.
4. Turn the servo to the closed position. Put the tray on the body, two round locators centre it, and screw the pinion to the output flange with four M2 × 6 screws.
5. Lower both racks into the tray from above, so that their ends are equally far from the pinion. Check that they move together.
6. Put on the front plate. Tighten the two M3 × 16 screws next to the pinion and behind the servo, then the two M3 × 8 screws in the corners.
7. Put the fingers on the racks and fix each with an M3 × 6 screw. You can change them later without taking the gripper off.

### Printing

| Part | Lies on | Supports |
|---|---|---|
| Body | the socket for J6 | inside the socket and under the overhang next to it |
| Tray, front plate, pinion, racks | a flat face | no |
| Fingers | the narrow side, away from the screw hole | no |

The racks have 0.2 mm of clearance per side, parameter `slide_clr`. Print the tray, the pinion and one rack first and check that the rack slides freely.

## J3 travel

0° is the forearm folded along the upper arm, 180° is the straight arm. The wrist is straight (J5 at 0°).

| J4 | First contact | Use | Smallest gap |
|---|---|---|---|
| 0° | −2.6° and 306.6° | 3° to 304° | 2.3 mm |
| any angle | 32.4° and 283° | 34° to 282° | 2.7 mm |

The wrist meets the J2 housing first. The check used the real housings and the real upper arm, which is never the nearest part.

With the gripper the lower limit is 5°, see [Room for the arm](#room-for-the-arm-1).

## Check before printing

- **ST3215 case.** The rear screw holes in the model match the Waveshare drawing within 0.05 mm. In the Waveshare 3D model they are blind and 3 mm deep. Measure the depth on a real servo, because a screw longer than 7 mm would press on the bottom.
- **J2 gears.** Print the pinion, the wheel and the cover first and check that they turn freely.
- **AS5600 board.** The shops give only the size of the board, 23 × 23. Measure the spacing of its holes and set `enc_pitch` in `j2_module.sc`, the 16 mm there is a guess. The ESP32 board has no I²C connector: GPIO21 and GPIO22 only go to its display, so in the stand the sensor wires have to be soldered to them.
- **HLS3915M case.** Measure the depth of the M2 holes. The M2 × 6 screws go 2.6 mm into the case and the M2 × 8 screws go 3 mm.
- **HLS3915M shaft ends.** The width over both ends, 34 mm, was scaled from the drawing.
- **Cutouts of the stand and the control box.** The sizes of the XT60 socket, the power switch, the GX12 socket, the emergency stop button, the relay and the height of the ESP32 board are not from datasheets. Measure the real parts first. There is only 0.6 mm of plastic between the XT60 cutout and its screw holes. The hole for the SP21 socket follows the catalogue.
- **M5 and M6 inserts.** The hole sizes are typical values. Print a test piece with your inserts.
- **Gripper.** Nothing in it has been printed yet. Check the depth of the M2 holes in the servo first, the screws go 3 mm into the case.

The real gripper was checked only on the round base, not on the stand. The arm with J5 bent has been checked only in the picking poses. The room for the cable loops is only calculated.

## Still open

Not designed:

- firmware of the sensor board in the round base

Not selected:

- cables inside the arm and the adapter cable between J3 and J4
