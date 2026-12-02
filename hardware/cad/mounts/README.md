# Mount designs

The student's own mount designs (see [`../README.md`](../README.md)). Status: **DESIGNED, not yet printed or fitted.**

## LIDAR rack + C920 mast

| File | What it is |
| --- | --- |
| `mast-rack_v1.stl` | Student's original (2026-12-01): legs, LIDAR rack, two 1.2 m printed posts, C920 rack. One 1.285 m piece |
| `mast_rack_v2.py` | **v2 design source** (CadQuery). Parameters at the top: `TUBE_OD`, `FIT`, `TUBE_LENGTH`, `MAST_BEHIND_LIDAR`, `LIDAR_HOLES`. Run `python mast_rack_v2.py` to regenerate every STEP/STL |
| `lidar-rack_v2.*` | Legs + LIDAR rack + sleeve for the aluminium tube (one print) |
| `c920-head_v2.*`, `c920-platform_v2.*` | Collar clamped on the tube top + tilting C920 platform (1/4"-20 screw) |
| `tube-test-ring_v2.*` | Print first to check the tube fit |
| `cable-clip_v2.*` | Holds the C920 USB cable on the tube (print 4) |
| `mast_assembly_v2.py` | Builds the assembly from the parts above (run after `mast_rack_v2.py`) |
| `mast-assembly_v2.step` / `.glb` | Whole mast assembled: named, coloured parts (opens in Inventor / Fusion 360). The S2 and C920 are plain boxes of their published outer sizes, not their real shapes |
| `mast-assembly_v2.pdf` | 2-page review sheet for Dr Wright: elevation and plan with key dimensions, parts, fixings, v1 vs v2, items to confirm |

`.step` opens in Fusion 360 for editing; `.stl` goes to the slicer.

**What v2 keeps from v1 (checked to within 0.1 mm against the STL):** 4 legs, 8.1 mm wide, 60 mm long,
2.7 mm M3 holes, 58 x 49 mm pattern; LIDAR rack at 70-80 mm; front cable slot; C920 platform top at 1295 mm (same Z
origin as v1).

**What changed and why (decisions #43):** the two 1.2 m printed posts became one aluminium tube directly behind the
LIDAR (decisions #42). Estimates (PLA E ~3 GPa, 20 x 1.5 mm aluminium tube, ~0.26 kg at the top): camera movement for a
1 N push at the top ~43 mm (v1) -> ~2 mm (v2); sway frequency ~1.3 Hz -> ~5.9 Hz; LIDAR scan blocked ~31 deg at the sides
(v1, two posts) -> ~16 deg straight behind (v2). v1 holds the weight (buckling ~23 N); the problem was stiffness, and a
1.285 m part cannot be printed.

**Hardware:** 4 x M3 x 10 (LIDAR, from underneath, counterbored so they go 4 mm into the S2, its limit [H1]);
4 x M3 x 12 + nuts (pinch clamps); 1 x M3 x 30 + nyloc nut (tilt pivot); 1 x 1/4"-20 x 3/8" camera screw; v1 leg screws.

**Print:** PLA or PETG, 4 walls, 40% gyroid. Rack upside down (top face on the bed, no supports); head upright;
platform upside down.

**Still open before printing:**
- `TUBE_OD` is assumed 20 mm: measure the mast.
- S2 hole spacing unknown (datasheet drawing only): the rack has 4 diagonal slots for any square pattern of 21-42 mm.
  Export `third_party/lidar2 v1.f3d` as STEP and set `LIDAR_HOLES`.
- The sleeve hangs down to 4 mm above the robot, 26-67 mm behind the rear legs: check that space is free.
- For the `laser_filters` box (decisions #42): tube centre is 70 mm behind the LIDAR centre, 20 mm wide.

3D viewer of v2 next to v1: claude.ai artifact "Mast rack v2" (student's account).
