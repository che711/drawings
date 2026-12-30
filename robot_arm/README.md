# Robot arm

A 6-axis desktop robot arm with the proportions of the uFactory Lite 6 at scale 0.6. Every joint is built the same way: an elbow housing, a servo that slides in from below, two thin bearings and an output hub that carries the next link.

**Work in progress.** The joints, the wrist, the forearm and the base stand are designed, the upper arm and the gripper are not. Nothing has been printed yet.

| Joint module, J1–J3 | Wrist module, J4–J6 |
|---|---|
| ![Section through the J1–J3 joint with the ST3215 servo](images/joint_section.png) | ![Section through the wrist joint with the HLS3915M servo](images/wrist_section.png) |

## Files

| File | What it is |
|---|---|
| `joint_module.sc` | joint for J1, J2 and J3 with the ST3215 servo |
| `wrist_module.sc` | joint for J4, J5 and J6 with the HLS3915M servo |
| `wrist_assembly.sc` | three wrist modules and the J5 offset link |
| `forearm_link.sc` | forearm, the link from J3 to J4 |
| `base_stand.sc` | stand that holds J1 and the electronics, the link from J1 to J2 and two table clamps |
| `elbow_folding_study.sc` | collision check of the arm on the stand, not for printing |

## Hardware

Quantities are for the whole arm, but only for the parts designed so far. The upper arm and the gripper will need more M3 screws and inserts.

### Servos and bearings

| Item | Qty | Where |
|---|---|---|
| Feetech ST3215, 12 V version (ST-3215-C018, 1:345) | 3 | J1–J3 |
| Metal horn for the ST3215, 25T, Ø20, four M3 holes on a Ø14 circle | 3 | J1–J3, not always sold with the servo |
| Feetech HLS3915M, 12 V (HL-3915-C001) | 4 | J4–J6 and the gripper |
| 6806 bearing, 30 × 42 × 7 | 6 | two in each of J1–J3 |
| 6705 bearing, 25 × 32 × 4 | 6 | two in each of J4–J6 |

The ST3215 is also sold in 7.4 V versions that look the same. Check the voltage before you order.

### Screws and inserts

| Item | Qty | Where |
|---|---|---|
| M3 × 6 screw | 3 | centre of the ST3215 horn, one per servo |
| M3 × 8 screw, head up to Ø6 | 12 | output hub to the ST3215 horn, 4 per joint |
| 2.0 × 6 self-tapping screw for plastic, head up to Ø4.2 | 12 | ST3215 case to the housing, 4 per joint. 4 mm of the housing is under the head, so 2 mm goes into the case |
| M2 × 6 screw, head up to Ø4 | 18 | J4–J6, 6 per joint: 4 in the output flange, 2 in the servo case next to the shaft |
| M2 × 8 screw, head up to Ø4 | 6 | J4–J6, 2 per joint, in the far end of the servo case |
| M3 brass heat-set insert, 4 mm long, for a Ø4 hole | 36 | 4 in each of the six output hubs, 4 in the J5 offset link, 4 in the forearm, 4 in the shoulder riser |
| M3 × 8 screw | 16 | link joints on the Ø52 tube: 4 each in the J2 housing, the J3 housing, the shoulder riser and the forearm |
| M3 × 6 screw | 16 | link joints on the Ø40 tube, 4 in each J4–J6 housing and 4 in the J5 offset link |

The lengths of the link screws are calculated from the wall thickness and the insert depth. On the Ø40 tube use M3 × 6 only, because a longer screw sticks out into the cable space.

The M3 × 8 screws of the horn sit at the bottom of 29 mm deep wells, so you need a long driver.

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

### Electronics

| Item | Qty | Notes |
|---|---|---|
| 12 V 8.5 A adapter, for example Mean Well GST120A12 | 1 | stays outside the stand. Its plug has to be replaced with an XT60 |
| Waveshare Servo Driver with ESP32, 65 × 30 | 1 | works from a computer over USB or on its own |
| Automotive relay, 12 V 30 A, 28 × 28 × 25 | 1 | cuts the power of the servos |
| Emergency stop button, normally closed, for a Ø22 hole | 2 | one on the body, one on a cable |
| XT60 panel socket, round 12 V 20 A switch, GX12 2-pin socket | 1 each | rear panel |
| Fuses with holders | 4 | 5 A for J1–J3, 3 A for J4–J6 and the gripper, 3 A for the Raspberry Pi, 1 A for the ESP32 board |
| Raspberry Pi 5, 5 V 5 A converter (Pololu D36V50F5), 40 × 40 × 10 fan for 12 V | 1 each | optional, the space is reserved |

- **Servo power does not go through the ESP32 board.** The board is limited to 5 A, and one chain through all the servos would overload the small connectors. J1–J3 and J4–J6 with the gripper get separate fused wires. Each wrist servo needs its own tap from the power wire. Take only data and ground from the board.
- **Emergency stop.** Both buttons are in series in the coil circuit of the relay. Without the remote button, put a plug with a jumper into the GX12 socket, otherwise the servos stay off. The arm falls when the power is cut.
- **Raspberry Pi.** Its power and HDMI connectors face the side wall, so it is powered through the pin header.

### Cables

The ST3215 has a 5264-3P connector and the HLS3915M has a PH1.25-3P, so the bus needs an adapter cable between J3 and J4. The HLS3915M specification shows one in the box.

## Printed parts

All parts are PETG. Mass is for one piece at 100% infill without supports.

| Part | Qty | Size, mm | Mass, g |
|---|---|---|---|
| J1–J3 housing | 3 | 67.5 × 52 × 76 | 72 |
| J1–J3 bearing spacer | 3 | Ø42 × 4 | 1.3 |
| J1–J3 output hub | 3 | Ø52 × 35.9 | 43 |
| J4–J6 housing | 3 | 51.3 × 40 × 53.5 | 18 |
| J4–J6 bearing spacer | 3 | Ø32 × 4 | 0.6 |
| J4–J6 output hub | 3 | Ø40 × 28.8 | 10 |
| J5 offset link | 1 | 107.3 × 40 × 77.3 | 39 |
| Forearm link | 1 | 59 × 52.7 × 52 | 35 |
| Stand body | 1 | 172 × 172 × 61 | 288 |
| Ballast tray | 1 | 172 × 172 × 11 | 154 |
| Corner foot | 4 | 60 × 60 × 11 | 37 |
| Lid, left and right | 1 each | 172 × 86 × 9 | 52 |
| Rear panel | 1 | 172 × 63.5 × 13.5 | 37 |
| J1 strap | 1 | 79 × 29.6 × 15 | 21 |
| Shoulder riser | 1 | Ø52 × 75 | 59 |
| Raspberry Pi tray | 1 | 105 × 55.8 × 7.5 | 14 |
| ESP32 tray | 1 | 85 × 31 × 7.5 | 7 |
| Power tray | 1 | 52 × 46 × 2.5 | 7 |
| Clamp frame | 2 | 102 × 46 × 24 | 75 |
| Clamp pad | 2 | Ø22 × 8 | 4 |
| Clamp knob | 2 | Ø33 × 12 | 12 |

The arm is about 510 g, the stand with the shoulder riser and both clamps is about 1020 g. The J5 offset link needs supports, also inside the tube.

Print the forearm standing on the open end of the J3 socket, with the dome up. It needs supports inside the dome, under the wall inside the socket and under the lower half of the J4 spigot. The supports inside come out through the Ø46 socket. The socket and the spigot have only 0.1 mm of clearance per side, so turn on elephant foot compensation and clean the spigot after printing.

The stand parts print without supports:

| Part | Lies on |
|---|---|
| Stand body, ballast tray, shoulder riser, board trays | the bottom face, as assembled |
| Corner feet, lids | the top face |
| Rear panel | the outer face |
| J1 strap | the 79 × 29.6 side |
| Clamp frame | the side of the C shape |
| Clamp pad, clamp knob | a flat face |

The body and the tray leave only 4 mm on each side of a 180 × 180 bed, so a brim can be 3 mm wide at most.

## Base stand

| Assembled, with the table clamps | Without the lids, the J1 strap and the riser |
|---|---|
| ![Base stand with two table clamps](images/base_stand.png) | ![Inside of the base stand: J1 module, boards, relay and emergency stop](images/base_stand_open.png) |

J1 lies inside the stand, so the arm can fold fully at any angle of J1. The top of the stand is 79 mm above the table and the J2 axis is 210 mm above it.

### Assembly

1. Press in all the inserts. Press the M2.5 nuts into the trays from below and hold them with a drop of glue.
2. Put the steel plate into the tray, set the four corner feet and the body on it, and tighten the four M5 screws from below.
3. Screw in the three trays without the boards. The ports of the Raspberry Pi and the emergency stop button would cover some of these screws.
4. Fit the boards, the relay, the fuses and the emergency stop button.
5. Assemble J1 completely outside the stand. Pull its cable through the opening under the tube, lower J1 into the saddle and tighten the strap.
6. Fit the rear panel, then the shoulder riser on the J1 hub.
7. Leave about 120 mm of free cable between the slot in the lids and the tie slots of the riser. This is the loop for ±170° of J1.
8. Fit the lids. They come off without removing the arm.

To service J1, take off the lids and the strap and lift J1 out together with the arm.

### Stability

The stand weighs about 2.25 kg with solid parts and without the electronics. The stretched arm with 100 g of load would need twice its torque to tip the stand. With lighter infill this margin drops to about 1.9. This is a static estimate, so use the clamps or bolts for fast moves. The clamps fit table tops up to 45 mm thick.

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
| J2, elbow folded to 3° | 5° forward, 150° back |
| J2, straight arm | touches the table before the stand, by calculation |
| J3, vertical upper arm | the stand does not limit it |

A bent wrist can reach the stand, so set limits in the software.

## J3 travel

0° is the forearm folded along the upper arm, 180° is the straight arm. The wrist is straight (J5 at 0°).

| J4 | First contact | Use | Smallest gap |
|---|---|---|---|
| 0° | −2.6° and 306.6° | 3° to 304° | 2.3 mm |
| any angle | 30.6° and 285.5° | 32° to 284° | 2.5 mm |

The wrist meets the J2 housing first. The check used the real housings, but the upper arm was only a Ø52 tube with a 33 mm sideways offset. Repeat it when the upper arm and the J2 gear stage are designed.

## Check before printing

- **ST3215 horn screw.** The J1–J3 output hub is flat and solid where it touches the horn, so there is no room for the head of the M3 × 6 centre screw. The hub needs a recess there. Without this screw only the friction of the spline keeps the hub from sliding out.
- **ST3215 case.** The rear screw holes in the model match the Waveshare drawing within 0.05 mm. In the Waveshare 3D model they are blind and 3 mm deep. Measure the depth on a real servo, because a screw longer than 7 mm would press on the bottom.
- **HLS3915M case.** Measure the depth of the M2 holes. The M2 × 6 screws go 2.6 mm into the case and the M2 × 8 screws go 3 mm.
- **HLS3915M shaft ends.** The width over both ends, 34 mm, was scaled from the drawing.
- **Stand cutouts.** The sizes of the XT60 socket, the power switch, the GX12 socket, the emergency stop button, the relay and the height of the ESP32 board are not from datasheets. Measure the real parts first. There is only 0.6 mm of plastic between the XT60 cutout and its screw holes.
- **M5 and M6 inserts.** The hole sizes are typical values. Print a test piece with your inserts.

The arm with J5 bent and the room for the cable loops have not been checked yet.

## Still open

Not designed:

- upper arm, the link from J2 to J3
- gripper
- 2:1 gear stage on J2: the joint needs about 16.4 kg·cm, and one ST3215 is rated for 10 kg·cm. It will make the J2 housing larger, so check the top of the shoulder riser again

Not selected:

- cables and the adapter cable between J3 and J4
