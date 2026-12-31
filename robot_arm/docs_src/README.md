# Source of the PDF descriptions

These scripts build `robot_arm_description.pdf` (English), `robot_arm_description_ru.pdf` (Russian) and `images/dimensions.png` of the [robot arm](../README.md).

## Build

You need Python 3 with the packages from `requirements.txt`, Google Chrome and the Noto Sans font.

```
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
PYTHON=.venv/bin/python ./build.sh          # result in build/
PYTHON=.venv/bin/python ./build.sh install  # also replaces the files in robot_arm/
```

If Chrome has another name, set `CHROME`, for example `CHROME=chromium`.

## Files

| File | What it is |
|---|---|
| `doc.py` | text, tables and page layout, English and Russian side by side |
| `figs.py` | figures: labels and dimension lines over the renders, wiring diagrams, Russian labels |
| `proj.py` | cameras of the renders and points of the arm, places the labels |
| `dims.py` | drawing with the overall dimensions for the README |
| `check.py` | compares the part lists with the README, every `missing` must be `[]` |
| `img/` | renders from SolidCraft with a transparent background |
| `cameras.json` | cameras of the renders |

## Changing the text

Every text is a pair `t(english, russian)`. The build stops with `MISMATCH` if the numbers in the pair differ. Change the README as well: both describe the same arm.

## Changing the renders

The labels fit only if the new render has the same camera, size and pose of the arm as the old one. The cameras are orthographic (`fov` 0) and are listed in `cameras.json` with the hidden or isolated bodies. The scenes were temporary and are not saved:

- `hero`, `left`, `side`, `front`, `back_r`, `back_l`: the arm on the square stand, table clamps hidden.
- `dim_*`, `round_hero`: a copy of `gripper_arm_study.sc` with the arm in different poses.
- `grip`, `grip_open`: `gripper.sc` in a new design, fingers partly open.
- The others show single modules, made from their own models.

The cameras of `box_open`, `box_rear` and `round_open` were not recorded.
