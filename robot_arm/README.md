# Robot arm

A 6-axis desktop robot arm with the proportions of the uFactory Lite 6 at scale 0.6. Every joint is built the same way: an elbow housing, a servo that slides in from below, two thin bearings and an output hub that carries the next link.

**Work in progress.** The joints and the wrist are designed, the base, the links and the gripper are not. Nothing has been printed yet.

| Joint module, J1–J3 | Wrist module, J4–J6 |
|---|---|
| ![Section through the J1–J3 joint with the ST3215 servo](images/joint_section.png) | ![Section through the wrist joint with the HLS3915M servo](images/wrist_section.png) |

## Files

| File | What it is |
|---|---|
| `joint_module.sc` | joint for J1, J2 and J3 with the ST3215 servo |
| `wrist_module.sc` | joint for J4, J5 and J6 with the HLS3915M servo |
| `wrist_assembly.sc` | three wrist modules and the J5 offset link |

## Hardware

Quantities are for the whole arm, but only for the parts designed so far. The base, the links, the forearm and the gripper will need more M3 screws and inserts.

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
| M3 brass heat-set insert, 4 mm long, for a Ø4 hole | 28 | 4 in each of the six output hubs, 4 in the J5 offset link |
| M3 × 8 screw | 12 | link joints on the Ø52 tube, 4 in each J1–J3 housing |
| M3 × 6 screw | 16 | link joints on the Ø40 tube, 4 in each J4–J6 housing and 4 in the J5 offset link |

The lengths of the link screws are calculated from the wall thickness and the insert depth. On the Ø40 tube use M3 × 6 only, because a longer screw sticks out into the cable space.

The M3 × 8 screws of the horn sit at the bottom of 29 mm deep wells, so you need a long driver.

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

The whole set is about 475 g. The J5 offset link needs supports, also inside the tube.

## Check before printing

- **ST3215 horn screw.** The J1–J3 output hub is flat and solid where it touches the horn, so there is no room for the head of the M3 × 6 centre screw. The hub needs a recess there. Without this screw only the friction of the spline keeps the hub from sliding out.
- **ST3215 case.** The rear screw holes in the model match the Waveshare drawing within 0.05 mm. In the Waveshare 3D model they are blind and 3 mm deep. Measure the depth on a real servo, because a screw longer than 7 mm would press on the bottom.
- **HLS3915M case.** Measure the depth of the M2 holes. The M2 × 6 screws go 2.6 mm into the case and the M2 × 8 screws go 3 mm.
- **HLS3915M shaft ends.** The width over both ends, 34 mm, was scaled from the drawing.

Collisions of the wrist with J3 and the upper arm, and the room for the cable loops, have not been checked yet.

## Still open

Not designed:

- base
- links between J1, J2 and J3
- forearm with an adapter from the Ø52 to the Ø40 tube
- gripper
- 2:1 gear stage on J2: the joint needs about 15 kg·cm, and one ST3215 is rated for 10 kg·cm

Not selected:

- 12 V power supply. By the servo specifications all seven servos draw 4.7 A together at rated load and 14.1 A when stalled
- servo controller board
- cables
