# Robot arm with eight hobby servos

A 6-axis desktop arm with a gripper, driven by eight TD-8120MG servos and an Arduino UNO.

**Draft.** The layout, the fits and the joint movement are modelled. Nothing has been printed yet, and the arm is too heavy for its servos, see [Torque](#torque).

![The arm in a working pose](images/arm_posed.png)

The layout follows the [Robotic Arm 5.0 by FABRI creator](https://www.youtube.com/watch?v=mH10h8SrDmM). The parts are drawn from scratch, no files of that project were used. Bearings in J1 and J3 to J6 are an addition.

## Files

| File | What it is |
|---|---|
| `arm_draft.sc` | the whole arm with joints. Bodies named `REF` are bought parts |

The dimensions are plain numbers, not parameters yet.

## Layout

![Servos, bearings and electronics inside the arm](images/arm_inside.png)

| Joint | Movement | Drive |
|---|---|---|
| J1 | base, ±90° | one servo in the base, 6810 bearing |
| J2 | shoulder, ±90° | two servos back to back on one axis |
| J3 | elbow, ±90° | one servo, 6807 bearing on the other side |
| J4 | forearm roll, ±90° | one servo, 6807 bearing |
| J5 | wrist pitch, ±90° | one servo, 6807 bearing on the other side |
| J6 | wrist roll, ±90° | one servo, 6807 bearing |
| Gripper | opens to 44 mm | one servo, pinion m1.5 z18 and two racks |

| Size | mm |
|---|---|
| Height from the table, arm straight up | 502 |
| J2 to J3 | 100 |
| J3 to J5 | 135 |
| J5 to the finger tips | 124, with a 72 mm sideways offset |
| J2 to the finger tips, arm stretched out | about 360 |
| Leg tips from the centre | 225 |

![The base with three of its five legs](images/base.png)

The base and the legs follow the look of the arm in the video. The base is one part with five sockets. Each leg has a tenon that slides into its socket with 0.2 mm of clearance per side, and one M3x8 screw from below holds it in a heat-set insert. Only the tips touch the table, so the base stands 3 mm above it. Each tip has a recess for a 12 mm rubber foot.

The USB and power openings are in a flat bay at the back, between two legs. The turntable has a skirt that covers the step on top of the base.

The cables run inside: through the hollow bearings of J3 and J5, next to the horns of J1, J4 and J6, and through the slot between the two J2 servos.

## Torque

Calculated for the arm stretched out horizontally, with PETG parts at 60 % of their solid mass. The load hangs 345 mm from J2.

| Load | J2, two servos | J3 | J5 |
|---|---|---|---|
| none | 17.8 kg·cm | 8.5 kg·cm | 0.1 kg·cm |
| 100 g | 21.2 kg·cm | 10.9 kg·cm | 1.2 kg·cm |

One servo stalls at 20 kg·cm at 6 V, according to its datasheet. A hobby servo should hold only about a third of that for a long time, about 7 kg·cm, or 13 for the pair in J2. So J2 and J3 are overloaded with the arm stretched out, even without a load.

## Checks

- No overlaps in the start pose, with J1 turned by 36°, at both ends of J2, J3 and J5, and in one mixed pose.
- **The gripper hits a leg** when it reaches down to the table right above that leg (J2 60°, J3 60°, J1 0°). Between two legs (J1 36°) the same pose is clear.
- J1, J4, J6 and the gripper were checked only in some poses.
- **The gripper can hit the elbow** when it points back along the forearm (J5 near 90°) and J4 is turned. With J4 at 90° it is clear up to J5 = 80°.
- The arm does not tip over: with 100 g and the arm stretched out, the centre of mass is 96 mm from the axis, and the nearest edge of the feet is at 178 mm (calculated).

## Before printing

1. Make the parts lighter or choose stronger servos for J2 and J3.
2. Measure a real servo and its horn. The case comes from the [datasheet drawing](https://www.mantech.co.za/Datasheets/Products/td8120mg-220871.pdf). The horn is an assumption: Ø20 × 4 mm with four M3 holes on a Ø14 circle.
3. Print one leg and test its tenon in the socket. The base with its sockets is 166 × 172 mm and a leg is 163 mm long, so both fit a 180 × 180 mm bed. A solid leg is 92 cm³, so use a low infill.
4. Round the outer edges of the arm, count the screws and check the cable paths with real plugs.
