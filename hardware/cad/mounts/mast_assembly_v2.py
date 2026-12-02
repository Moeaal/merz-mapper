"""Merz Mapper - mast assembly v2 (LIDAR rack, aluminium tube, C920 head) for review.

Run:  python mast_assembly_v2.py   (needs cadquery; uses mast_rack_v2.py in this folder)
Writes mast-assembly_v2.step (named, coloured parts; opens in Inventor / Fusion 360) and mast-assembly_v2.glb.

The RPLIDAR S2 and C920 are ENVELOPES (plain boxes) from the manufacturers' published outer sizes, not their real
shapes: S2 77 x 77 x 38.85 mm (SLAMTEC spec page); C920 with clip 94 W x 71 D x 43.3 H mm (Logitech spec page).
Replace them with the real STEP models once exported.
"""
from pathlib import Path

import cadquery as cq

import mast_rack_v2 as m

OUT = Path(__file__).resolve().parent
PRINT = cq.Color(0.37, 0.83, 0.60)      # printed parts
ALU = cq.Color(0.72, 0.74, 0.77)
SENSOR = cq.Color(0.15, 0.15, 0.17, 0.85)

S2 = (77.0, 77.0, 38.85)
C920 = (71.0, 94.0, 43.3)               # depth (x), width (y), height (z), with clip
TUBE_WALL = 1.5                         # assumed wall thickness of the aluminium tube


def build() -> cq.Assembly:
    a = cq.Assembly(name="merz_mast_v2")
    a.add(m.rack(), name="lidar_rack_v2 (printed)", color=PRINT)
    tube = (cq.Workplane("XY").workplane(offset=m.TUBE_STOP_Z).center(m.MAST_X, 0)
            .circle(m.TUBE_OD / 2).circle(m.TUBE_OD / 2 - TUBE_WALL).extrude(m.TUBE_LENGTH))
    a.add(tube, name=f"aluminium_tube_{m.TUBE_OD:g}x{TUBE_WALL:g}x{m.TUBE_LENGTH:g}", color=ALU)
    a.add(m.head(), name="c920_head_v2 (printed)", color=PRINT)
    a.add(m.platform(), name="c920_platform_v2 (printed)", color=PRINT)
    for i, z in enumerate((330, 620, 910, 1180), start=1):
        a.add(m.cable_clip(), name=f"cable_clip_{i} (printed)", color=PRINT, loc=cq.Location((m.MAST_X, 0, z)))
    lidar = (cq.Workplane("XY").workplane(offset=m.RACK_Z0 + m.RACK_T).center(*m.LIDAR_C)
             .rect(S2[0], S2[1]).extrude(S2[2]))
    a.add(lidar, name="RPLIDAR_S2_envelope_77x77x38.85 (not real shape)", color=SENSOR)
    cam = (cq.Workplane("XY").workplane(offset=m.TOP_Z).center(m.MAST_X + 18, 0)
           .rect(C920[0], C920[1]).extrude(C920[2]))
    a.add(cam, name="C920_envelope_94x71x43.3 (not real shape)", color=SENSOR)
    return a


if __name__ == "__main__":
    asm = build()
    asm.save(str(OUT / "mast-assembly_v2.step"))
    asm.save(str(OUT / "mast-assembly_v2.glb"))
    print("wrote mast-assembly_v2.step / .glb")
