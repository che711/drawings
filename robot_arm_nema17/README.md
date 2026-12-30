# Robot arm with NEMA17 motors

A larger 6-axis arm driven by stepper motors, for loads the small [robot arm](../robot_arm/) cannot lift.

**Early stage.** Only the J2 reducer and its test stand are modelled, see [j2_reducer](j2_reducer/). Nothing has been printed yet. The other joints wait for the test.

## Targets

Confirmed on 2026-12-30. The arm moves parts on a table. J2 must turn at 25 to 45° per second.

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
| Wrist motors behind the elbow, J3 motor at the shoulder | 500 g | 9.1 N·m | 3.6 N·m |

The part masses are assumed. Motors in the joints: wrist joint 405 g, J3 module 810 g, upper arm 200 g, forearm 120 g, gripper 250 g. Motors moved: upper arm with a belt 350 g, elbow 300 g, three wrist motors with mounts 990 g, forearm 250 g, wrist 350 g, gripper 250 g. The load hangs 80 mm beyond the flange. Speeding up to 45° per second in 0.4 s adds about 1 N·m. Repeat the calculation when the real parts are known.

The J2 reducer is designed for the worst row, 11.3 N·m, and is tested at 1.5 times more, 17 N·m.

**Most of the torque goes into lifting the motors, not the load.** With motors in the joints, dropping the load from 500 g to 100 g lowers J2 only from 11.3 to 9.0 N·m. So the layout matters more than the size of the motors.

## Motor and reducer for J2

Three drafts were compared in `j2_reducer_drafts.sc`. **Variant B was chosen.**

| | A | B, chosen | C |
|---|---|---|---|
| Motor | NEMA23 | NEMA17, 60 mm | NEMA17, 60 mm |
| Reducer | EG23 planetary 20:1 on the J2 axis | EG17 planetary 20:1 and a 2.5:1 belt | 3:1 belt and a printed cycloidal gearbox 20:1 |
| Torque at 45° per second, full current | not known, 23.7 N·m at standstill | 19.8 N·m | 12.5 to 17 N·m |
| Play of the gearbox at 500 mm | up to 2.9 mm | up to 1.2 mm | not known |

- B keeps NEMA17 on every joint, and the belt divides the play of the gearbox by 2.5.
- C depends on the efficiency of a printed gearbox. Published tests of printed cycloidal gearboxes give 48 to 92%.
- The finished design differs a little from draft B: a 425 mm belt instead of 450 mm, and a second support for the small pulley.

## Proposed layout

| Joint | Proposal |
|---|---|
| J1 | NEMA17 in the base, belt or cycloidal gearbox |
| J2 | NEMA17 under the shoulder, planetary gearbox and belt, 50:1 in total, see [j2_reducer](j2_reducer/) |
| J3 | motor near the J2 axis, belt along the upper arm |
| J4 | motor behind the elbow, so that it balances the forearm |
| J5, J6 | short NEMA17 motors near the elbow, belts through the forearm |

- Every joint needs an angle sensor or a limit switch, because a stepper does not know its angle at start.
- Steppers get hot at full current and PETG gets soft at about 70 °C. Keep the motors in open air and limit the current.
- The arm falls when the power is cut. Consider a brake or a spring on J2.

## Decisions to make

1. Reducer for J3: the same gearbox with a belt along the upper arm, or something lighter.
2. A brake or a spring on J2.
3. Controller and power supply, 24 V is the usual choice for this size.

## Order of work

1. Done: confirm the targets and repeat the torque calculation.
2. Done: choose the J2 reducer from three drafts.
3. The J2 reducer and the stand are designed. **Next: print them** and measure torque, play and temperature with a weight on a lever, see [the test](j2_reducer/README.md#test).
4. Go on only if the reducer holds 1.5 times the needed torque. Then design J3, the links, J1, the wrist, the gripper and the base.

## Similar open projects

| Project | Size | Load | Reducer on J2 |
|---|---|---|---|
| [Thor](https://github.com/AngelLM/Thor) | 625 mm high | 750 g with the gripper | NEMA17 with a 5:1 gearbox and printed gears, about 30:1 in total, worked out from the firmware settings |
| [PAROL6](https://github.com/PCrnjak/PAROL6-Desktop-robot-arm) | 408 mm reach | 0.5 to 1 kg | NEMA17, 60 mm, with a steel EG planetary gearbox 20:1 |
| [Forte](https://arxiv.org/html/2507.15693v1) | 467 mm reach | 0.63 kg | NEMA23, 2.5:1 belt and 7.5:1 cable drive |

The author of PAROL6 [calls plastic gearboxes](https://hackaday.io/project/191860/log/222436-parol6-mechanical-structure) in the earlier robots of the project a big mistake: unreliable and too flexible.
