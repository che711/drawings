# M3 and M4 tap holders

A handle for a hand tap and a cap that covers the cutting end. The square end of the tap goes into a socket and is locked with an M2 set screw. Magnets hold the cap in place.

| Overview | Section |
|---|---|
| ![M3 and M4 holders with caps on](images/preview.png) | ![Section along the axis: socket, screw and tap channel](images/section.png) |

## Files

| File | What it is | Size, mm |
|---|---|---|
| `tap_holders.sc` | SolidCraft source with all four parts | |
| `tap_holders.step` | the same model in STEP | |
| `stl/holder_M3.stl` | M3 holder | Ø22 × 63 |
| `stl/cap_M3.stl` | M3 cap | Ø20.6 × 82 |
| `stl/holder_M4.stl` | M4 holder | Ø26 × 68 |
| `stl/cap_M4.stl` | M4 cap | Ø21.6 × 82 |

In the STL files the holder stands on the end of its handle and the cap stands with its open side down.

## Which taps fit

| | M3 | M4 |
|---|---|---|
| Shank square | 2.6 | 3.3 |
| Shank diameter | 3.5 | 4.5 |
| Socket depth | 10 | 10 |
| Tap protrusion from the holder, max | 60 | 60 |
| Tommy bar hole | Ø5.2 | Ø6.2 |

Shank sizes vary between manufacturers. Measure your tap before printing.

## Hardware

For one holder with a cap:

| Item | Qty | Where |
|---|---|---|
| M2 brass heat-set insert for a Ø3.2 × 4.5 hole | 1 | side of the holder neck |
| M2 headless set screw, up to 6 mm long | 1 | in the insert, clamps the square of the tap |
| Ø3 × 1 mm magnets | 24 | 8 pockets, a stack of 3 in each: 4 pockets in the holder and 4 in the cap |

## Assembly

1. Heat-set the M2 insert into the side hole in the neck.
2. Glue in the magnets in stacks of 3. Check the polarity before gluing: the holder and cap magnets must attract each other.
3. Push the square end of the tap into the socket and tighten the screw. The screw must not stick out of the neck, or the cap will not fit.
4. Put the cap on.

## Adjusting the model

Dimensions are set by parameters in `tap_holders.sc`:

| Parameter | Value | What it changes |
|---|---|---|
| `s3`, `s4` | 2.6 and 3.3 | tap square |
| `clr` | 0.15 | square socket clearance, total for both sides |
| `tap_l` | 60 | tap protrusion, which sets the cap length |
| `cap_clr` | 0.3 | clearance between the cap and the neck, per side |
| `mag_d`, `mag_h` | 3 and 3 | magnet diameter and stack height |
| `mag_clr` | 0.2 | magnet pocket clearance, per side |
| `D3`, `H3`, `D4`, `H4` | 22 × 45 and 26 × 50 | handle diameter and length |
