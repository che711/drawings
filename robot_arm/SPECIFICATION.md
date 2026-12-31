# Robot arm: specification

**Draft of 2026-12-31, partly agreed.** The main choices are made, the items marked Proposed still need approval. This file says what the finished arm must do and how to check it. The design itself, with dimensions, parts and assembly, is described in the [README](README.md).

Every requirement has a status:

| Status | Meaning |
|---|---|
| Decided | chosen by the project owner |
| Model | follows from the current models or calculations |
| Proposed | a suggestion, needs the owner's approval |

## 1. Purpose

A 6-axis desktop arm with a gripper that picks up small objects of up to 100 g and moves them around a table. It is also a platform for learning robot kinematics and control. It is controlled over Wi-Fi or a USB cable. *(Decided)*

It works indoors on a level table, at 15 to 30 °C, with a person nearby. *(Proposed)*

**Not included:** camera and object recognition, ROS 2, work without supervision, and the arms in `robot_arm_nema17` and `robot_arm_8servo`. Only the gripper mechanism is taken from `robot_arm_8servo`. *(Proposed)*

## 2. What exists and what is left

| Part | State |
|---|---|
| Joints J1–J6, both links, wrist | modelled, not printed |
| Square stand; round base with a control box | modelled, not printed |
| Gripper | designed in `gripper.sc`, not printed |
| Cables inside the arm, adapter cable between J3 and J4 | routes proposed, cables not selected |
| Firmware of the ESP32 board and the program for the computer | not started |

## 3. Requirements

### 3.1 The arm

| ID | Requirement | Status |
|---|---|---|
| A1 | Six rotary joints and a gripper, proportions of the uFactory Lite 6 at scale 0.6 | Decided |
| A2 | Reach from the J2 axis to the tool flange about 300 mm | Model |
| A3 | Load 100 g, held 65 mm from the flange, in any allowed pose | Load decided, distance from the model |
| A4 | Joint travel at least as in the table below | Model |
| A5 | Repeatability at the gripper 3 mm or better: ten approaches to one point fit in a circle of Ø6 mm | Proposed |
| A6 | Joint speed 30° per second with the full load, reached in no less than 0.5 s | Proposed |
| A7 | J1–J3 use the ST3215 servo, 12 V. J4–J6 and the gripper use the HLS3915M, 12 V | Decided |
| A8 | J2 has a 2:1 gear stage | Decided |
| A9 | The arm stands on the round base, with the electronics in the control box | Decided |
| A10 | The base does not tip with the arm stretched out and 100 g of load. Static margin at least 1.5 | Proposed |

A5 has not been tested. The play in the J2 gears alone moves the flange by about 2 mm, and the play of the servos is not known.

A6 limits the acceleration because J2 has little torque in reserve. At this rate the acceleration adds at most 4% to the load of J2.

| Joint | Travel on the round base |
|---|---|
| J1 | ±170° |
| J2, elbow folded to 5° | 8° forward, 148° back |
| J3 | 5° to 304° with J4 at 0°, 34° to 282° at any angle of J4. 180° is the straight arm |
| J4 | ±170° |
| J5 | ±130° |
| J6 | ±170° |

### 3.2 Gripper

The mechanism comes from [`robot_arm_8servo/arm_draft.sc`](../robot_arm_8servo/): a pinion on the servo moves two racks, and two fingers slide apart in parallel.

**The gripper cannot be copied as it is.** Its body fits another servo and another J6. It is also too heavy: with the lighter HLS3915M servo it would weigh about 173 g, and J2 would need 19.8 kg·cm but can hold only about 17.9. So the mechanism stays and the body is designed again.

| ID | Requirement | Status |
|---|---|---|
| G1 | Pinion, two racks and two parallel fingers, as in `arm_draft.sc`. The tooth size may change | Decided |
| G2 | Drive: HLS3915M, number 7 on the servo bus | Decided |
| G3 | Fits the collar of the J6 hub, Ø35.8 × 8 mm, with four M3 screws | Model |
| G4 | Mass with the servo and screws up to 90 g | Proposed |
| G5 | Short fingers: length from the flange to the finger tips up to 75 mm | Decided |
| G6 | Opens to at least 40 mm | Proposed |
| G7 | Each finger presses with at least 5 N. The force is limited in software | Proposed |
| G8 | Fingers can be replaced without taking the gripper off the arm | Proposed |

- **G4.** The model weighs 79 g with the servo and about 89 g with the screws, whose mass is an estimate. At 90 g J2 needs about 16.4 kg·cm, which leaves a margin of about 9%.
- **G5.** With the elbow folded and the wrist straight, a 75 mm gripper clears the base by only 7 mm. The mount, the servo and the racks take about 46 mm, so about 29 mm is left for the fingers. In `arm_draft.sc` the fingers are 62 mm long. With such fingers the arm could fold only with a bent wrist, and the J2 margin would drop to about 5%.
- **G6.** The model opens to 41 mm.
- **G7.** By calculation the servo gives about 20 N per finger at its rated torque, without friction losses.
- The collision checks were repeated with the real gripper on the round base. The elbow folds only to 5°, because at 3° the tray can hit the J2 housing. See [Room for the arm](README.md#room-for-the-arm-1).

### 3.3 Printing and hardware

| ID | Requirement | Status |
|---|---|---|
| P1 | Every printed part fits a 180 × 180 mm bed | Decided |
| P2 | PETG. PETG-CF is also allowed for the gears, the housing and the cover of J2 | Decided |
| P3 | Threads in printed parts are brass heat-set inserts, M3 to M6 | Decided |
| P4 | Any servo can be replaced without breaking a printed part or cutting a cable | Proposed |
| P5 | No printed part gets hotter than 60 °C. PETG gets soft at about 70 °C | Proposed |

### 3.4 Electronics

| ID | Requirement | Status |
|---|---|---|
| E1 | A 12 V 8.5 A adapter outside the arm. Its voltage never exceeds 12.6 V, the limit of the ST3215 | Decided, limit from the datasheet |
| E2 | Controller: Waveshare Servo Driver with ESP32. It connects over USB and over its own Wi-Fi | Decided |
| E3 | Servo power does not go through the ESP32 board. J1–J3 have their own 5 A fuse, J4–J6 and the gripper a 3 A fuse | Decided |
| E4 | Current limits are set in the servos, so that a stalled servo does not overload a connector | Proposed |
| E5 | Cables allow the full travel of every joint without pulling or touching moving parts | Model |
| E6 | Space is kept for a Raspberry Pi 5. The first version works without it | Space decided, the rest proposed |
| E7 | The first version works without the AS5600 angle sensor on J2. Its place stays in the model | Decided |

E7 avoids a second board with its own firmware, which is neither written nor tested. The price is requirement S3: the arm always starts from the parked pose. Without the sensor the software cannot tell which turn the J2 servo is on.

### 3.5 Software

| ID | Requirement | Status |
|---|---|---|
| C1 | The arm is controlled over Wi-Fi and over a USB cable. Both give the same functions | Decided |
| C2 | The ESP32 board runs its own firmware: it takes commands from both connections, drives the servos and watches the connection | Proposed |
| C3 | A Python program on a computer calculates the moves and sends them to the board | Proposed |
| C4 | Setup: servo numbers 1 to 7, zero positions, travel and current limits | Proposed |
| C5 | Moves the joints to given angles, and the gripper to a given opening | Proposed |
| C6 | Moves the gripper to a given point and direction, also along a straight line | Proposed |
| C7 | Saves positions and repeats a sequence of them from a file | Proposed |
| C8 | Shows the angle, load, current, voltage and temperature of every servo | Proposed |
| C9 | Refuses a move that goes beyond the joint limits or hits the table, the base or the arm itself | Proposed |
| C10 | Only one connection controls the arm at a time. While the USB connection is in use, commands over Wi-Fi are refused | Proposed |
| C11 | The board joins an existing Wi-Fi network, or opens its own if there is none. Access needs a password | Proposed |

- **C2.** Wi-Fi can deliver commands with delays. The board therefore gets a move as a series of points in advance and times the motion itself, otherwise the arm would jerk.
- **C6.** The axes of J4, J5 and J6 meet at one point, so the joint angles can be calculated with formulas, without a search.

### 3.6 Safety

| ID | Requirement | Status |
|---|---|---|
| S1 | Two emergency stop buttons in series, one on the control box and one on a cable. Either one cuts the power of all servos through a relay | Decided |
| S2 | After an emergency stop the arm does not move until it gets a new command | Proposed |
| S3 | The arm starts only from the parked, folded pose. On a normal shutdown it folds into this pose first, then the servos switch off | Start decided, shutdown proposed |
| S4 | If the connection in use is lost, Wi-Fi or USB, the board stops the arm within 0.5 s and holds its position | Proposed |
| S5 | If a servo reaches 60 °C, the arm parks and reports it | Proposed |
| S6 | The emergency stop works without the board, the computer and Wi-Fi. A stop command over Wi-Fi does not replace the buttons | Proposed |

**The arm falls when its power is cut, and the gripper may drop the object.** There are no brakes. Keep hands and fragile things out from under it: 380 mm around the J1 axis with the 75 mm gripper.

## 4. Order of work

Each stage starts after the previous one has passed.

| Stage | Work | Done when |
|---|---|---|
| 1 | Agree on this specification | no requirement is left as Proposed |
| 2 | Buy one ST3215, one HLS3915M and the parts listed in [Check before printing](README.md#check-before-printing), and measure them | the models match the real parts |
| 3 | Print and test the J2 module | test T1 passes |
| 4 | Design the gripper | G1 to G8 are met in the model, collision checks are repeated |
| 5 | Select the cables and make the adapter between J3 and J4 | lengths are tried on a printed joint |
| 6 | Print everything else, assemble and wire | tests T2 and T3 pass |
| 7 | Write the firmware and the program | C1 to C11 work on the arm over both connections |
| 8 | Acceptance | tests T4 to T8 pass |

J2 goes first because it has the smallest margin, about 11% with the assumed 80 g gripper. If it fails T1, there are two ways out: the [J2 module with a NEMA17 motor](j2_nema17/), which also needs a stepper driver and a place for it, or a smaller load.

## 5. Acceptance tests

| ID | Test | Pass | Checks |
|---|---|---|---|
| T1 | J2 module on the bench: a horizontal lever loaded to 17.7 kg·cm, which is 590 g at 300 mm minus the lever's own weight, for 10 minutes | the angle changes by no more than 1°, the servo stays below 60 °C, the teeth are not damaged | A8, P5 |
| T2 | Press each emergency stop button in turn, then release it | both servo lines drop to 0 V, nothing moves after the release | S1, S2 |
| T3 | Turn every joint slowly from end to end with all cables in place | no contact, no pulled cable | A4, E5 |
| T4 | Hold 100 g with the arm stretched out for 10 minutes | the base does not tip, every servo stays below 60 °C | A3, A10, P5 |
| T5 | Approach one point ten times from different sides and mark it on paper | all marks fit in a circle of Ø6 mm | A5 |
| T6 | Move a 100 g object, up to 40 mm wide, between two points 20 times in a row over USB, then 20 times over Wi-Fi | at least 19 successful moves in each series, no servo above 60 °C | A3, A6, G4–G7, C1, C5–C7 |
| T7 | Unplug the USB cable during a move. Turn off the Wi-Fi network during another one. Ask for a point below the table. Shut down normally | the arm stops within 0.5 s both times, refuses the point, parks before switching off | C9, S3, S4 |
| T8 | Send a move over Wi-Fi while USB controls the arm. Press the emergency stop during a move over Wi-Fi | the move is refused, both servo lines drop to 0 V | C10, S6 |

For T6 choose points 212 to 245 mm from the J1 axis. In this ring the arm picks straight down at any angle of J1. Closer in, it can do so only between the legs. The ring was checked with the real gripper.

## 6. What must be delivered

- `.sc` models of all parts, including the gripper
- STEP files, and STL files of the printed parts
- list of bought parts with exact names
- wiring diagram with the final cable types and lengths
- source code of the firmware and the program, with instructions for setup and first start
- updated README and both PDF descriptions
- filled-in results of tests T1 to T8

## 7. Decisions made on 2026-12-31

| Question | Decision |
|---|---|
| Main task | moving objects of up to 100 g, and learning to control the arm |
| Gripper | the mechanism from `robot_arm_8servo` with a new body and short fingers |
| Base | the round base with the control box |
| Angle sensor on J2 | not in the first version |
| Control | over Wi-Fi and over a cable |

The square stand is not part of this specification. Its model stays in the folder.
