# SG90 servo brackets (M3)

Two 3D-printed ways to hang an SG90 / MG90S / FS90R micro servo under the board, shaft horizontal,
both with 2x M3 screws 36 mm apart, so one board takes either:

- **Cradle** (`Servo_SG90_Bracket_M3`): front plate with a window, walls and floor; servo screwed by its tabs.
- **U-strap** (`Servo_SG90_UBracket_M3`): like the N20 metal U bracket, an 8 mm band clamps the servo flat
  against the board bottom. No servo screws, 1293 mm3 of plastic instead of 3091.

| Cradle | U-strap |
|---|---|
| ![Cradle assembly](video/sg90_cradle_assembly.gif) | ![U-strap assembly](video/sg90_ustrap_assembly.gif) |

Repository: https://github.com/abourdim/servo_bracket_design

Assembly guide (interactive 3D): https://claude.ai/artifact/78k1MVVofTP91ujaEKR69z

## Folders

| Folder | What |
|---|---|
| `cad/` | `bracket_sg90.py` (cradle) and `bracket_sg90_U.py` (U-strap), parametric, servo sizes at the top; STEP / STL / WRL of each |
| `kicad/SERVO_kicad_lib/` | Symbols + footprints `Servo_SG90_Bracket_M3` and `Servo_SG90_UBracket_M3`, 3D models of each with the servo |
| `lightburn/` | Top-view templates 1:1 for each design (normal and 90 deg). Red = cut M3 holes, blue = engrave outline, green = info only |
| `sg90_assembly_page/` | Source of the assembly web page (index.html, parts.json + parts.js, render) and `animate.html` (the video timeline) |
| `video/` | Assembly animations, cradle (23 s) and U-strap (22 s): `_16x9.mp4` (1280x720), `_9x16.mp4` (1080x1920, reels), `.gif` (640 px), posters |
| `jlcpcb/` | STEP files and settings to order both brackets in nylon from JLCPCB's 3D printing service, see `ORDER.md` |
| `tools/record_server.py` | Local server that serves the page and saves recorded frames to `video/` |

## Key numbers

| | Cradle | U-strap |
|---|---|---|
| M3 holes (D 3.2, origin = midpoint) | 36 mm apart | 36 mm apart |
| Board edge max, from the hole line toward the horn | 14.8 mm | 10.6 mm |
| Shaft below the board bottom | 8.35 mm | 6.1 mm |
| Shaft offset (away from the cable) | 5.2 mm | 5.2 mm |
| M3 screw | M3x8, no washer under the nut | M3x8 |
| Servo screws | 2x M2 self-tappers (tab pilots D 1.8, 27.5 mm) | none |

Cradle window 23.3 x 12.7 mm (0.25 mm a side). U-strap inside 23.2 x 11.4 mm, so it grips
an 11.8 mm SG90 and a 12.2 mm MG90S even at the +-0.3 mm print tolerance of JLC3DP nylon. Tighten until snug: the ears
stay 0.4 to 0.8 mm off the board, do not close that gap.
Cradle M3 nut clears the tab boss by 0.56 mm, so no washer under it.

## Rebuild

```bash
freecad.cmd -c "exec(open('cad/bracket_sg90.py').read())"
```

```bash
freecad.cmd -c "exec(open('cad/kicad_models.py').read())"
```

```bash
freecad.cmd -c "exec(open('cad/bracket_sg90_U.py').read())"
```

The first rebuilds the cradle STEP/STL/WRL, the second re-exports the cradle KiCad 3D models into `kicad/SERVO_kicad_lib`,
the third rebuilds the U-strap and its KiCad 3D models in one go.

## Re-render the animation

Start `python3 tools/record_server.py`, open `http://localhost:8766/animate.html?rec=1` (add `&fmt=tall` for 9:16, `&design=u` for the U-strap; U frames are named `u_wide_` / `u_tall_`) and wait for "Done". Then:

```bash
ffmpeg -framerate 30 -i video/wide_%04d.png -c:v libx264 -pix_fmt yuv420p -crf 20 video/sg90_cradle_assembly_16x9.mp4
```

Timeline, captions and camera moves are the `parts_C` / `cams_C` / `caps_C` (cradle) and `parts_U` / `cams_U` / `caps_U` (U-strap) arrays in `animate.html`.
After rebuilding the U-strap, run `cad/web_parts_U.py` in FreeCAD to refresh `parts.json` and `parts.js`.

## Notes

- Measure your servo first (body, tab pitch, shaft offset): clones vary by +-0.3 mm.
- The footprint is board-only like the N20 one: if the 3D model is hidden in KiCad, show unspecified models in the 3D viewer.
- Print the U-strap with the U shape flat on the bed (8 mm tall), 4 perimeters.
- The U-strap videos and GIF show the first version (tighten until the ears touch). The current strap is 0.6 mm shallower inside:
  stop when the servo is snug.
- Neither design is printed or test-fitted yet.
