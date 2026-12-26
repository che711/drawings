# Under-desk drawer

A small drawer that slides on two rails screwed to the underside of a table. The rails run along the long sides of the drawer. The drawer opens 100 mm and stops, so it cannot fall out.

| Drawer open | Section through the rail and the stop |
|---|---|
| ![Drawer pulled out of the two rails](images/preview.png) | ![Section: 45° runner in the rail, stop lug in the groove](images/section.png) |

## Files

| File | What it is | Size, mm |
|---|---|---|
| `under_desk_drawer.sc` | SolidCraft source with all three parts | |
| `under_desk_drawer.step` | the same model in STEP | |
| `stl/drawer.stl` | drawer | 106 × 152 × 25 |
| `stl/rail_left.stl` | left rail | 24 × 152.5 × 11.9 |
| `stl/rail_right.stl` | right rail | 24 × 152.5 × 11.9 |

Left and right are as you see them from the front of the drawer. The rails are mirrored, so print one of each.

## Dimensions

| | Width | Depth | Height |
|---|---|---|---|
| Drawer, outside, without runners | 96 | 152 | 25 |
| Drawer, inside | 92 | 148 | 23 |
| Space needed under the table, closed | 140 | 152.5 | 27.4 |

## Printing

The STL files are already turned the right way: the drawer stands on its floor and the rails lie on the side that touches the table. No supports are needed, because the runners and the rails meet at 45°. Every part fits a 180 mm bed.

The clearances have not been tested in print yet. Print the rails first and check the fit on the drawer before you drill the table. If the drawer is too tight, increase the clearances listed in [Adjusting the model](#adjusting-the-model).

## Hardware

| Item | Qty | Where |
|---|---|---|
| 3.5 × 16 mm countersunk wood screw | 4 | two in each rail |

The screws go about 12 mm into the table, so the table top must be thicker than that.

## Assembly

![Left rail next to the drawer, the stop lug lines up with the opening in the runner](images/assembly.png)

Put the rails on the drawer before you screw them to the table. Each rail has a small stop lug near its front end, and it enters the groove of the runner only through the opening in the side.

1. Place the rails beside the drawer with their open ends to the front. The closed end goes to the back.
2. Move the drawer 30 mm forward from the rails, so the lugs line up with the openings, and push the rails on from the sides.
3. Push the drawer in until it stops.
4. Hold the set against the table and mark the four holes. They form a rectangle of 127 mm across and 122.5 mm along the rails.
5. Drill pilot holes and tighten the screws. Check that the drawer moves freely before the final turn.

To take the drawer out later, unscrew one rail.

## Adjusting the model

Dimensions are set by parameters in `under_desk_drawer.sc`:

| Parameter | Value | What it changes |
|---|---|---|
| `drawer_w`, `drawer_d`, `drawer_h` | 96, 152, 25 | drawer width, depth and height, outside |
| `wall`, `floor_t` | 2 and 2 | wall and floor thickness |
| `clr_top` | 0.4 | clearance above the runner |
| `clr_slope` | 0.5 | vertical clearance at the 45° slope |
| `clr_side` | 0.5 | clearance beside the runner, per side |
| `travel` | `drawer_d - 52` | how far the drawer opens |
| `screw_d`, `screw_head_d` | 4 and 8 | screw hole and countersink diameter |
| `pull_w`, `pull_h` | 44 and 13 | finger cutout in the front |

The rails follow the drawer size on their own.
