# J2 reducer and test stand

The shoulder drive of the [large arm](../README.md), designed on its own so that it can be printed and tested before the rest of the arm. A NEMA17 stepper turns a steel 20:1 planetary gearbox, and a belt adds 2.5:1. The total ratio is 50:1.

**Nothing has been printed yet.** All numbers are from the models, the datasheets or calculation.

| Section along the J2 axis | From the motor side | On the test stand |
|---|---|---|
| ![Section: motor, gearbox, small pulley on two supports, belt, pulley hub, two bearings, sensor](images/j2_reducer_section.png) | ![Reducer from the motor side](images/j2_reducer_back.png) | ![Reducer on the stand with a 500 mm lever](images/j2_test_stand.png) |

- `j2_reducer.sc`: the reducer. The arm or the test lever fits between the cheeks.
- `j2_test_stand.sc`: the stand, with the reducer linked from the first file. After a change in the reducer, run Update Links in the stand.

## Numbers

| | Value |
|---|---|
| Torque J2 needs, arm stretched out with 500 g | 11.3 N·m |
| Test torque, 1.5 times more | 17 N·m |
| Torque at 25° per second, 2.1 A / 1.7 A | 23 / 18.7 N·m |
| Torque at 45° per second, 2.1 A / 1.7 A | 19.8 / 16 N·m |
| Current to hold 11.3 / 17 N·m | about 0.8 / 1.2 A |
| Gearbox output at 17 N·m | 7.1 N·m, the gearbox allows 12 N·m |
| Belt force at 17 N·m | 355 N, about 540 N allowed with 10 teeth in mesh |
| Play of the gearbox, seen at J2 | up to 8 arcmin, 1.2 mm at 500 mm |
| Size | 173 mm along the J2 axis, 98 mm deep and 188 mm high with the belt |
| Printed parts | 691 g at 100% infill |

- The torque in motion comes from the seller's curve of the same motor with a 5:1 gearbox at 24 V, with 90% efficiency of that gearbox taken out. The values at 1.7 A are scaled in proportion.
- **At 1.7 A and 45° per second the margin is 1.4, not 1.5.** With the full load keep J2 at 25 to 35° per second.
- The belt limit comes from an Ammeraal HTD5M datasheet. Check the value of your belt.

## Hardware

### Reducer

| Item | Qty | Where |
|---|---|---|
| NEMA17 stepper 17HS24-2104S, 60 mm, 0.65 N·m, 2.1 A | 1 | |
| Planetary gearbox EG17-G20, 20:1, Ø8 shaft | 1 | for a motor with a 5 mm shaft, 24 mm long |
| Belt 425-5M-15, HTD, 85 teeth | 1 | not GT3 or 5MGT |
| Pulley 24-5M-15 with flanges, 28 mm long, bore 8 mm | 1 | often sold with a 6 mm pilot bore, then it must be bored |
| Dowel pin 8 × 22 | 1 | outer support of the small pulley |
| Bearing 608, 8 × 22 × 7 | 1 | outer bearing plate |
| Bearing 6810, 50 × 65 × 7 | 2 | cheeks |
| AS5600 board, 23 × 23, with a diametric magnet Ø6 × 2.5 | 1 | angle sensor |
| M5 insert, 9.5 mm long | 18 | 16 in the frame, 2 in the right cheek |
| M4 insert, 8.1 mm long | 4 | posts of the carrier |
| M3 insert, 5.7 mm long | 2 | left cheek |
| M3 insert, 4 mm long | 4 | sensor bracket |
| M5 × 30 screw with washer | 4 | carrier through the right cheek into the frame |
| M5 × 20 countersunk screw | 2 | right cheek to the frame, under the carrier |
| M5 × 20 screw with washer | 6 | left cheek to the frame |
| M5 × 25 screw | 2 | belt tension |
| M4 × 25 screw with washer | 6 | pulley hub to the arm |
| M4 × 20 screw with washer | 6 | left hub to the arm |
| M4 × 20 screw | 4 | outer bearing plate |
| M4 × 10 screw with washer | 4 | gearbox to the carrier |
| M3 × 20 screw | 2 | sensor bracket |
| M3 × 8 screw | 4 | motor to the gearbox |
| M3 × 6 screw | 4 | AS5600 board |

### Stand

| Item | Qty | Where |
|---|---|---|
| Square bar 20 × 20 × 500, aluminium profile or steel tube | 1 | lever |
| Rubber 36 × 31 × 3 | 2 | stop posts |
| M5 insert, 9.5 mm long | 7 | 4 in the posts, 2 in the lever hub, 1 in the load clamp |
| M4 insert, 8.1 mm long | 12 | lever hub, 6 per side |
| M5 × 16 screw with washer | 8 | frame and posts, from below |
| M5 × 25 screw | 2 | lever hub |
| M5 × 16 screw | 1 | load clamp |
| Carabiner and strap, 10 mm hole | 1 | load |
| Two F-clamps, or four M6 screws | | base to the table |

## Printed parts

PETG or PETG-CF, mass at 100% infill without supports. All parts fit a 180 × 180 bed. The cheeks are 175 mm long.

| Part | Size, mm | Mass, g | Lies on | Supports |
|---|---|---|---|---|
| Frame | 49 × 80 × 64 | 161 | the bottom | no |
| Cheek right | 20 × 80 × 175 | 100 | the inner face, lugs up | no |
| Cheek left | 10 × 80 × 175 | 98 | the inner face | no |
| Drive carrier | 38 × 80 × 62 | 65 | the gearbox side, posts up | no, a short bridge over the pilot recess |
| Outer bearing plate | 8 × 80 × 34 | 23 | the outer face | no |
| J2 pulley hub, 60 teeth | Ø94 × 47 | 190 | the small end | no |
| J2 left hub | Ø53 × 18 | 34 | the arm side, magnet up | no |
| Spacer ring, 2 pieces | Ø55 × 3.9 | 2 each | either face | no |
| Sensor bracket | 16 × 30 × 64 | 16 | the flat outer face | no |
| Stand base | 150 × 175 × 12 | 390 | the top face | no |
| Stop post, 2 pieces | 36 × 41 × 110 | 159 each | the bottom | no |
| Lever hub | 46 × 80 × 74 | 236 | one of the bearing sides | no, a 20 mm bridge in the channel |
| Load clamp | 36 × 30 × 58 | 60 | a side with the bar channel open | no |

The need for supports was judged by eye, not in a slicer. For the hub, the cheeks, the carrier and the lever hub use at least 5 walls and 40% infill. For the base and the posts 25% is enough.

**Print a short test first:** the toothed rim of the pulley hub, 5 mm high, and one bearing seat. The belt must sit down in the grooves all the way round. The grooves are 0.2 mm wider than the nominal profile.

## Assembly

1. Press in all the inserts. Glue the magnet into the left hub.
2. Screw the motor to the gearbox and tighten its clamp screw through the round window.
3. Screw the gearbox to the carrier.
4. **Take the key out of the gearbox shaft.** Put the pulley on with the hub toward the carrier. One set screw must stand in the empty keyway. Use thread locker. A pulley with a 3 mm keyway is better, then the key stays in.
5. Fix the dowel pin in the free end of the pulley bore with retaining compound.
6. Screw both cheeks to the frame. Press the 6810 bearings in from the outside.
7. Slide the motor from the right through both cheeks. Fix the carrier with four M5 × 30 screws, as high as the slots allow and not tight.
8. Put the belt round the small pulley, then fit the outer bearing plate with the 608 bearing.
9. Hold the lever hub or the arm between the cheeks with a spacer ring on each side. Push in both hubs from the outside and tighten the M4 screws crosswise.
10. Slip the belt sideways onto the large pulley.
11. Turn the two tension screws evenly until the belt is tight, then tighten the four carrier screws.
12. Fit the sensor bracket with the board. The gap to the magnet must be about 1.5 mm.

The carrier moves 4 mm up from the nominal position to fit the belt, and 2.5 mm down to tighten it.

## Test

**Safety**

- Clamp the base at the edge of the table. The lever and the load are outside the table.
- **When the power is cut, the lever falls.** Hang the load on a strap 30 to 50 mm above a thick piece of foam or a box, so that the load lands there. The stop posts are made to catch the bare lever, not a falling load.
- Keep hands and feet away from under the load. Do not lift the full load more than 45° above horizontal.

**Load**, at 400 mm from the axis. The lever itself gives about 0.65 N·m, assumed for a 250 g bar and a 40 g clamp. Weigh yours.

| Torque at J2 | Load |
|---|---|
| 5.6 N·m | 1.3 kg |
| 11.3 N·m | 2.7 kg |
| 17 N·m | 4.2 kg |

**Order**

1. No load: turn from 0° to 90° and back 20 times. The belt must not climb or rub.
2. Play: power on, lever near vertical. Push the end by hand both ways and measure the movement at 400 mm. 1 mm is 8.6 arcmin.
3. Go through the loads in the table. At each one lift from 0° to 45° at 25° per second, then at 45° per second, 10 times. Compare the AS5600 angle with the step count.
4. Hold 11.3 N·m horizontally for 30 minutes and write down the temperature of the motor and the carrier.
5. Hold 17 N·m horizontally for 10 minutes.
6. Measure the play again.

| Check | Pass |
|---|---|
| Holds 17 N·m | 10 minutes, the sensor angle does not drift |
| Lifts 11.3 N·m at 25° per second | no lost steps |
| Lifts 17 N·m at 25° per second at 1.7 A | no lost steps |
| Play at 400 mm | up to 1.5 mm, not larger after the test |
| Temperature of the carrier | below 60 °C, PETG gets soft at about 70 °C |
| Belt | no skipped teeth, no white marks on the printed teeth |

If the belt skips, tighten it first. If the pulley turns on the shaft, order one with a keyway.

## Checked in the models

| Check | Result |
|---|---|
| Overlaps between all parts, reducer and stand | none |
| Drive unit 4 mm up and 2.5 mm down | clear, at least 0.85 mm |
| Lever from −15° to 195° in steps of 15° | clear, at least 1.5 mm to the cheeks, lands on the rubber at both ends |
| Rebuild with `belt_c` 103 mm and `brg_fit` 0.2 mm | works, no overlaps |

Wall thickness was checked by calculation only. The thinnest places are the 1 mm lip behind the 608 bearing and 1.8 mm next to the tension inserts and the lever inserts.

## Measure before printing

| Parameter | In the model | Why |
|---|---|---|
| `enc_pitch` | 16 mm | hole spacing of the AS5600 board, a guess |
| `pul_l`, `pul_f` | 28 and 20.5 mm | the small pulley, sellers allow ±1 mm |
| `gb_len`, `shaft_l` | 67 and 21.5 mm | the gearbox, ±0.5 mm |
| `ins_m5` | 6.4 mm | hole for your M5 inserts |

The seller gives no limit for the side load on the gearbox shaft. The outer bearing takes about two thirds of the belt force, but watch the shaft for play during the test.
