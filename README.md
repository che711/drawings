# Drawings

Models for 3D printing. Each project has its own folder with the source model, print files and a description.

| Project | What it is |
|---|---|
| [tap_holders](tap_holders/) | Holders for M3 and M4 taps with protective magnetic caps |
| [hilook_camera_clamp](hilook_camera_clamp/) | Table clamp and tilt stand for HiLook IPC-B140HA cameras |
| [under_desk_drawer](under_desk_drawer/) | Small drawer on two rails for the underside of a table |
| [robot_arm](robot_arm/) | Small 6-axis desktop robot arm with servos, work in progress |
| [robot_arm_nema17](robot_arm_nema17/) | Larger robot arm with NEMA17 motors, J2 reducer and test stand |
| [robot_arm_8servo](robot_arm_8servo/) | Desktop robot arm with eight hobby servos and an Arduino, draft |

## Project folder layout

```
project_name/
├── README.md     description, hardware, assembly
├── *.sc          parametric SolidCraft source
├── *.step        the same model for other CAD programs
├── stl/          parts to print
├── 3mf/          assembled models and slicer projects (optional)
└── images/       pictures for the description
```

All dimensions are in millimetres. `.sc` files open in SolidCraft, `.step` files open in any CAD program.

## License

[MIT](LICENSE), applies to every project in this repository.
