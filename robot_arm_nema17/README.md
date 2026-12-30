# Robot arm with NEMA17 motors

A larger 6-axis arm driven by stepper motors, for loads the small [robot arm](../robot_arm/) cannot lift.

**Planning stage.** There are no models yet. This page holds the starting numbers and the decisions to make before modelling.

## Targets

These are assumptions until they are confirmed.

| | Large arm | Small arm, for comparison |
|---|---|---|
| Proportions | uFactory Lite 6 at scale 1:1 | the same at scale 0.6 |
| Reach to the flange | about 500 mm | about 300 mm |
| Load | 500 g | 100 g |
| J2 to J3 | 200 mm | 120 mm |
| J3 to the centre of the wrist | 244 mm, with an 87 mm sideways offset | 146 mm |
| Printer bed | 180 × 180 mm | 180 × 180 mm |

## Torque

Static torque with the arm stretched out, without a safety margin.

| Layout | Load | J2 | J3 |
|---|---|---|---|
| Motors in the joints | 500 g | 11.3 N·m | 5.5 N·m |
| Motors in the joints | 100 g | 9.0 N·m | 3.9 N·m |
| Wrist motors moved toward the elbow | 500 g | at least 7.5 N·m | at least 4.0 N·m |

The last row does not count the weight of the moved motors, so the real values are higher. The part masses are assumed: wrist joint 405 g, J3 module 810 g, upper arm 200 g, forearm 120 g, gripper 250 g. Repeat the calculation when the real parts are known.

**Most of the torque goes into lifting the motors, not the load.** With motors in the joints, dropping the load from 500 g to 100 g lowers J2 only from 11.3 to 9.0 N·m. So the layout matters more than the size of the motors.

## Motor and reducer for J2

With a margin of 1.5, half of the holding torque while moving, and 75% efficiency:

| Motor | Ratio for 11.3 N·m | Speed of J2 at 300 rpm |
|---|---|---|
| NEMA17, 48 mm, 0.59 N·m | 77:1 | 23° per second |
| NEMA17, 60 mm, 0.65 N·m | 70:1 | 26° per second |

- Low-cost Ø36 planetary gearboxes allow about 3 N·m, so they do not fit J2 or J3.
- J2 and J3 need a cycloidal gearbox, a belt stage together with one, or a NEMA23 on J2.
- A higher motor speed makes the joint faster but lowers the torque of a stepper, so it needs the torque curve of the chosen motor.

## Proposed layout

| Joint | Proposal |
|---|---|
| J1 | NEMA17 in the base, belt or cycloidal gearbox |
| J2 | NEMA17 next to the shoulder, belt and a cycloidal gearbox, about 77:1 in total |
| J3 | motor near the J2 axis, belt along the upper arm |
| J4 | motor behind the elbow, so that it balances the forearm |
| J5, J6 | short NEMA17 motors near the elbow, belts through the forearm |

- Every joint needs an angle sensor or a limit switch, because a stepper does not know its angle at start.
- Steppers get hot at full current and PETG gets soft at about 70 °C. Keep the motors in open air and limit the current.
- The arm falls when the power is cut. Consider a brake or a spring on J2.

## Decisions to make

1. What the arm is for, its load and its reach.
2. NEMA17 on every joint, or NEMA23 on J2.
3. Cycloidal gearbox or belts for J2 and J3.
4. Speed. At 23° per second a 90° turn of J2 takes about 4 seconds.
5. Budget, controller and power supply, 24 V is the usual choice for this size.

## Order of work

1. Confirm the targets and repeat the torque calculation.
2. Choose the layout from two or three drafts.
3. Design the J2 reducer and print it alone. Measure its torque, play and temperature with a weight on a lever.
4. Go on only if the reducer holds 1.5 times the needed torque. Then design J3, the links, J1, the wrist, the gripper and the base.

## Similar open projects

| Project | Size | Load | Notes |
|---|---|---|---|
| [Thor](https://github.com/AngelLM/Thor) | 625 mm high | 750 g with the gripper | under €350 |
| [PAROL6](https://github.com/PCrnjak/PAROL6-Desktop-robot-arm) | 408 mm reach | 0.5 to 1 kg | weighs 5.5 kg |
| [Forte](https://arxiv.org/html/2507.15693v1) | 467 mm reach | 0.63 kg | under $215 |

Look at their reducers before designing a new one.
