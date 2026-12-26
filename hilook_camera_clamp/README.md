# HiLook camera clamp and tilt stand

Printed mounts for the HiLook IPC-B140HA-LDF/W and IPC-B140HA-LD/W cameras: a clamp for the edge of a table and a free-standing tilt stand. The parts share one mounting pattern, so the hinge post of the stand also fits the clamp.

| Tilt stand | Table clamp |
|---|---|
| ![Tilt stand with two legs, hinge post and camera plate](images/tilt_mount.png) | ![Table clamp with slotted camera platform, pad and knob](images/clamp.png) |

```
camera ──► [camera plate] ──► [hinge post] ──► [two legs]
   │                               └─────────► [table clamp]
   └─────────────────────────────────────────► [table clamp] (no tilt)
```

## Check before printing

- **Camera base.** The parts are designed for a Ø70 mm base with three Ø4.5 mm holes on a Ø55 mm circle. This comes from the LD/W datasheet. The LDF/W drawing shows the same Ø70 mm base but gives no hole dimensions, so measure yours. The slots accept hole circles from Ø36 to Ø60 mm.
- **Inserts.** The Ø5.6 mm holes in the legs suit typical M4 × 8.1 heat-set inserts (Ruthex type). If yours need another diameter, change `LegInsert1` and `LegInsert2` in `camera_tilt_mount.sc`.

## Files

| File | What it is |
|---|---|
| `camera_desk_clamp.sc`, `.step` | table clamp: SolidCraft source and STEP |
| `camera_tilt_mount.sc` | tilt stand source with both camera plates, one-piece and split, in the same place |
| `camera_tilt_mount.step` | tilt stand with the one-piece plate |
| `camera_tilt_mount_split.step` | tilt stand with the split plate |
| `3mf/camera_stand.3mf` | Bambu Studio project for the A1 mini, all parts on 6 plates |
| `3mf/camera_desk_clamp.3mf`, `3mf/camera_tilt_mount.3mf`, `3mf/camera_tilt_mount_split.3mf` | assembled models |

Parts in `stl/`:

| File | Part | Qty |
|---|---|---|
| `clamp_body.stl` | clamp body | 1 |
| `pad.stl` | Ø32 pressure pad | 1 |
| `knob.stl` | Ø45 knob for the M8 bolt head | 1 |
| `tilt_leg_left.stl`, `tilt_leg_right.stl` | legs, 206 × 16 × 12 mm | 1 each |
| `tilt_post.stl` | hinge post with a Ø70 flange | 1 |
| `tilt_camera_plate.stl` | one-piece Ø76 camera plate | 1 |
| `split_disc.stl`, `split_ear_left.stl`, `split_ear_right.stl` | split camera plate, replaces the one-piece plate | 1 each |

## Printing

Use PETG or ASA with 4–5 walls and at least 40% infill.

> **`camera_stand.3mf` is saved with PLA, 2 walls and 15% infill.** Change the material, walls and infill before slicing. The project also contains both camera plates: remove the one you don't need.

The STL files keep their position from the assembly, so turn the parts in the slicer:

| Part | Orientation | Supports |
|---|---|---|
| clamp body | on its side, so the whole C shape lies in the layer plane | under the tether lug on the back |
| pad, knob | flat | no |
| legs | flat, rubber foot sockets down; they fit a 180 mm bed diagonally | no |
| hinge post | flange down | no |
| one-piece plate | face of the disc down, ears up | under the ears where they pass the edge of the disc |
| split disc | face with the counterbores down | no |
| split ears | flat on the outer side | no |

Never print the clamp body standing up: the layers would split in the corners of the C.

## Tilt stand

The legs spread in a 45° V and reach about 150 mm forward from the post, which keeps the camera's centre of gravity between them. The hinge axis is 68 mm above the table.

An M4 screw locks the angle in one of five positions: −20° (up), 0°, +20°, +40° and +60° (down). At 0° the plate is vertical, like a wall, and the camera's own bracket still turns and tilts as usual.

### One-piece or split plate

| One-piece | Split |
|---|---|
| ![One-piece camera plate from the back](images/plate_one_piece.png) | ![Split camera plate from the back](images/plate_split.png) |
| One part and fewer screws. The joint between the disc and the ears lies along the layers, which is the weakest direction. | Three parts joined with M3 screws. Each part is loaded along its layers, and a broken part can be replaced on its own. |

For the one-piece plate use dry filament, 5–6 walls, at least 50% gyroid infill, the upper end of the nozzle temperature range and no more than 30% cooling.

### Hardware

| Item | One-piece plate | Split plate | Where |
|---|---|---|---|
| M4 brass heat-set insert, about 8 mm long | 4 | 4 | legs, Ø5.6 × 10 holes |
| M4 × 12 screw, DIN 912 | 4 | 4 | flange to legs |
| M6 bolt, 2 washers, wing nut or lock nut | M6 × 40 | M6 × 50 | hinge axis |
| M4 screw with a nut | M4 × 35 | M4 × 45 | angle lock |
| M4 × 25 screw, washer and nut | 3 | 3 | camera base to plate |
| M3 brass heat-set insert, about 5.7 mm long | – | 4 | split ears, Ø4.0 × 7 holes |
| M3 × 10 screw, DIN 912 | – | 4 | disc to ears |
| Self-adhesive rubber foot, Ø10–12 mm | 6 | 6 | under the legs |

### Assembly

1. Heat-set the four M4 inserts flush into the legs, at about 220 °C for PETG.
2. Split plate only: heat-set two M3 inserts into the end of each ear, push the ears into the pockets on the back of the disc and tighten four M3 × 10 screws from the front.
3. Put the post flange on the legs and tighten four M4 × 12 screws, two per leg. Use the two side holes and the two rear holes. The front hole is only for the clamp.
4. Slide the ears of the plate over the post, insert the M6 bolt, set the angle, insert the M4 lock screw and tighten the axis.
5. Screw the camera to the plate through the slots with the nuts at the back.
6. Stick the rubber feet into the sockets under the legs.

To reach the M3 screws of the split plate later, take the camera off first.

## Table clamp

Fits table tops 25–40 mm thick. The camera base or the flange of the hinge post sits in the Ø71 recess on top. Twelve slots, 30° apart, let you turn it towards the table or away from it.

### Hardware

| Item | Qty | Where |
|---|---|---|
| M8 × 50 bolt with full thread, DIN 933 | 1 | clamp screw |
| M8 nut | 2 | one in the pocket of the lower jaw, one as a lock nut |
| M4 screw, washer and nut | 3 | camera base or post flange to the platform |

### Assembly

1. Put an M8 nut into the pocket on top of the lower jaw.
2. Push the bolt head into the knob and run the lock nut onto the bolt.
3. Screw the bolt into the jaw nut from below and put the pad on its end.
4. Fix the camera or the hinge post in the recess with three M4 screws. For the post, use the front hole and the two rear holes of the flange. Fit the nuts from below through the side openings.
5. Clamp it to the table and tighten the lock nut.

The Ø7 eye on the back is for a safety cord tied to the table leg.
