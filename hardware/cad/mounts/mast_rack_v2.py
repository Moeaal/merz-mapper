"""Merz Mapper - LIDAR rack + C920 mast (v2).

Based on the student's v1 (`mast-rack_v1.stl`): the 4 legs, their 2.7 mm screw holes, the 58 x 49 mm leg
pattern and the rack heights are copied exactly. Changed (decisions #42): the two 1.2 m printed posts are
replaced by ONE aluminium tube directly behind the LIDAR, held in a printed sleeve; the C920 sits on a
printed tilting head clamped to the top of the tube.

Run:  python mast_rack_v2.py      (needs `pip install cadquery`)
Writes STEP (editable in Fusion 360) and STL (for the slicer) for each part next to this file.

Axes (same as v1): +X = front of the rover (the cable-slot tab), +Z = up, Z = 10 mm is the robot's top
surface where the legs stand. All sizes in mm.
"""
from pathlib import Path

import cadquery as cq

# ---------------------------------------------------------------- parameters you may need to change
TUBE_OD = 20.0          # aluminium mast outside diameter: MEASURE IT (round tube)
FIT = 0.4               # extra bore clearance for the tube (print the test ring first)
TUBE_LENGTH = 1250.0    # cut length; C920 platform top ends up TUBE_LENGTH + 35 above the robot surface
MAST_BEHIND_LIDAR = 70.0  # tube centre distance behind the LIDAR centre (further = smaller blind spot)

# LIDAR screw holes (RPLIDAR S2: 4 x M3 underneath, max 4 mm into the LIDAR - datasheet [H1]).
# None = adjustable diagonal slots that fit any square pattern of 21-42 mm side. Replace with the real
# positions, e.g. [(x, y), ...] relative to the LIDAR centre, once the S2 STEP is exported.
LIDAR_HOLES = None

# ---------------------------------------------------------------- copied from the student's v1 (do not change)
ROBOT_Z = 10.0                       # robot top surface (leg bottoms)
LEG_TOP_Z = 70.0                     # legs 60 mm long
LEG_XY = [(-95.0, 24.5), (-95.0, -24.5), (-37.0, 24.5), (-37.0, -24.5)]   # 58 x 49 pattern
LEG_OD, LEG_HOLE = 8.1, 2.7          # 2.7 mm = M3 self-tapping, screws come up from under the robot plate
RACK_Z0, RACK_T = 70.0, 10.0         # LIDAR rack: Z 70-80
TOP_Z = 1295.0                       # v1 C920 rack top surface
LIDAR_C = (-65.5, 0.0)               # centre of the v1 LIDAR square
SLOT = (-20.0, -5.0, -10.0, 10.0)    # v1 front cable slot x0, x1, y0, y1

# ---------------------------------------------------------------- derived
BORE = TUBE_OD + FIT
WALL = 4.0
SLEEVE_OD = BORE + 2 * WALL
MAST_X = LIDAR_C[0] - MAST_BEHIND_LIDAR
SLEEVE_BOTTOM_Z = ROBOT_Z + 4.0      # 4 mm clear of the robot
TUBE_STOP_Z = SLEEVE_BOTTOM_Z + 3.0  # floor the tube stands on
PIVOT_UP = 10.0                      # tilt pivot height above the collar top (platform underside is 9 mm above it)
OUT = Path(__file__).resolve().parent


def rack() -> cq.Workplane:
    top = RACK_Z0 + RACK_T
    # plate outline: LIDAR pad + front tab + rear neck to the mast sleeve, all corners rounded
    pad = cq.Workplane("XY").workplane(offset=RACK_Z0).center(*LIDAR_C).rect(81, 80).extrude(RACK_T)
    pad = pad.edges("|Z").fillet(14)
    tab = cq.Workplane("XY").workplane(offset=RACK_Z0).center(-12.5, 0).rect(35, 40).extrude(RACK_T)
    tab = tab.edges("|Z and >X").fillet(8)
    neck = (cq.Workplane("XY").workplane(offset=RACK_Z0).center((MAST_X + LIDAR_C[0] - 30) / 2, 0)
            .rect(abs(LIDAR_C[0] - 30 - MAST_X), 34).extrude(RACK_T))
    boss = cq.Workplane("XY").workplane(offset=RACK_Z0).center(MAST_X, 0).circle(SLEEVE_OD / 2 + 2).extrude(RACK_T)
    tail = (cq.Workplane("XY").workplane(offset=RACK_Z0).center(MAST_X - SLEEVE_OD / 2 - 4, 0)
            .rect(16, 18).extrude(RACK_T).edges("|Z and <X").fillet(4))   # covers the clamp ears from above
    plate = pad.union(tab).union(neck).union(boss).union(tail)
    try:   # round the inside corners where the pieces meet
        plate = plate.edges("|Z").fillet(4)
    except Exception:
        pass
    plate = plate.faces(">Z").edges().chamfer(1.0)

    # sleeve hanging under the plate (tube goes in from the top, 66 mm of grip)
    sleeve = (cq.Workplane("XY").workplane(offset=SLEEVE_BOTTOM_Z).center(MAST_X, 0)
              .circle(SLEEVE_OD / 2).extrude(top - SLEEVE_BOTTOM_Z))
    # clamp ears at the back (pinch bolts M3 x 12 + nuts)
    ear_w, ear_t = 9.0, 6.0
    ears = (cq.Workplane("XY").workplane(offset=SLEEVE_BOTTOM_Z)
            .center(MAST_X - SLEEVE_OD / 2 - ear_w / 2 + 2, 0).rect(ear_w + 4, 2 * ear_t + 2.0)
            .extrude(RACK_Z0 - SLEEVE_BOTTOM_Z + 0.5))   # ears run up into the plate: no overhang when printed upside down
    ears = ears.edges("|Z and <X").fillet(3)
    # two gussets from the sleeve to the plate underside
    gussets = None
    for y in (-11.0, 11.0):
        g = (cq.Workplane("XZ", origin=(0, y + 2, 0))
             .polyline([(MAST_X + SLEEVE_OD / 2 - 2, SLEEVE_BOTTOM_Z + 6), (MAST_X + SLEEVE_OD / 2 - 2, RACK_Z0),
                        (-101.0, RACK_Z0)]).close().extrude(4))
        gussets = g if gussets is None else gussets.union(g)
    body = plate.union(sleeve).union(ears).union(gussets)

    # legs (exact copy of v1)
    for x, y in LEG_XY:
        leg = cq.Workplane("XY").workplane(offset=ROBOT_Z).center(x, y).circle(LEG_OD / 2).extrude(LEG_TOP_Z - ROBOT_Z + 1)
        body = body.union(leg)
    for x, y in LEG_XY:   # blind M3 holes, open at the bottom, ending at the plate (as v1)
        body = body.cut(cq.Workplane("XY").workplane(offset=ROBOT_Z - 1).center(x, y).circle(LEG_HOLE / 2)
                        .extrude(LEG_TOP_Z - ROBOT_Z + 1))

    # tube bore with a floor, drain/cable hole in the floor
    body = body.cut(cq.Workplane("XY").workplane(offset=TUBE_STOP_Z).center(MAST_X, 0).circle(BORE / 2).extrude(200))
    body = body.cut(cq.Workplane("XY").workplane(offset=SLEEVE_BOTTOM_Z - 1).center(MAST_X, 0).circle(4).extrude(10))
    # clamp slit at the back of the sleeve, below the plate
    body = body.cut(cq.Workplane("XY").workplane(offset=SLEEVE_BOTTOM_Z - 1)
                    .center(MAST_X - SLEEVE_OD / 2 - 6, 0).rect(SLEEVE_OD / 2 + 14, 2.0)
                    .extrude(RACK_Z0 - 4 - SLEEVE_BOTTOM_Z + 1))
    for z in (SLEEVE_BOTTOM_Z + 12, RACK_Z0 - 16):   # M3 pinch bolts across the ears
        bx = MAST_X - SLEEVE_OD / 2 - ear_w / 2 + 1
        body = body.cut(cq.Workplane("XZ", origin=(0, 20, 0)).center(bx, z).circle(1.7).extrude(40))
        body = body.cut(cq.Workplane("XZ", origin=(0, -ear_t - 1 + 2.6, 0)).center(bx, z)
                        .polygon(6, 6.4).extrude(5))    # nut trap, 2.6 deep, -Y face (XZ normal is -Y)
        body = body.cut(cq.Workplane("XZ", origin=(0, ear_t + 1 - 3.0, 0)).center(bx, z)
                        .circle(3.1).extrude(-5))      # head recess, 3 deep, +Y face

    # front cable slot (v1)
    x0, x1, y0, y1 = SLOT
    body = body.cut(cq.Workplane("XY").workplane(offset=RACK_Z0 - 1).center((x0 + x1) / 2, (y0 + y1) / 2)
                    .rect(x1 - x0, y1 - y0).extrude(RACK_T + 2).edges("|Z").fillet(3))
    # LIDAR screws: from underneath, counterbored so M3 x 10 goes 4 mm into the LIDAR
    cb_depth = RACK_T - 6.0
    if LIDAR_HOLES:
        for hx, hy in LIDAR_HOLES:
            p = (LIDAR_C[0] + hx, LIDAR_C[1] + hy)
            body = body.cut(cq.Workplane("XY").workplane(offset=RACK_Z0 - 1).center(*p).circle(1.7).extrude(RACK_T + 2))
            body = body.cut(cq.Workplane("XY").workplane(offset=RACK_Z0 - 1).center(*p).circle(3.2).extrude(cb_depth + 1))
    else:
        import math
        for a in (45, 135, 225, 315):
            r0, r1 = 15.0, 30.0
            rm = (r0 + r1) / 2
            c = (LIDAR_C[0] + rm * math.cos(math.radians(a)), LIDAR_C[1] + rm * math.sin(math.radians(a)))
            for w, d in ((3.4, RACK_T + 2), (6.4, cb_depth + 1)):
                s = (cq.Workplane("XY").workplane(offset=RACK_Z0 - 1).center(*c)
                     .slot2D(r1 - r0 + w, w, angle=a).extrude(d))
                body = body.cut(s)
    # "forward" arrow engraved 0.6 mm into the top, so the rack is never fitted backwards
    arrow = (cq.Workplane("XY").workplane(offset=top - 0.6)
             .polyline([(-20, -2), (-10, -2), (-10, -5), (-3, 0), (-10, 5), (-10, 2), (-20, 2)]).close()
             .extrude(1))
    body = body.cut(arrow.translate((-98, 0, 0)))   # on the neck, behind the LIDAR
    return body


def head() -> cq.Workplane:
    """Collar on the tube top + fork for the tilting C920 platform."""
    collar_h, roof = 40.0, 4.0
    collar_top = TOP_Z - 24.0
    z0 = collar_top - collar_h
    collar = cq.Workplane("XY").workplane(offset=z0).center(MAST_X, 0).circle(SLEEVE_OD / 2).extrude(collar_h)
    ear_w, ear_t = 9.0, 6.0
    ears = (cq.Workplane("XY").workplane(offset=z0).center(MAST_X - SLEEVE_OD / 2 - ear_w / 2 + 2, 0)
            .rect(ear_w + 4, 2 * ear_t + 2.0).extrude(collar_h - 8))
    ears = ears.edges("|Z and <X").fillet(3)
    fork = None
    for y in (-11.0, 7.0):    # two fork plates, 4 mm thick, 14 mm gap for the tongue
        f = (cq.Workplane("XZ", origin=(0, y + 4, 0)).center(MAST_X, collar_top + PIVOT_UP)
             .circle(7).extrude(4))
        f = f.union(cq.Workplane("XY").workplane(offset=collar_top - 1).center(MAST_X, y + 2).rect(14, 4)
                    .extrude(PIVOT_UP + 1))
        fork = f if fork is None else fork.union(f)
    body = collar.union(ears).union(fork)
    body = body.cut(cq.Workplane("XY").workplane(offset=z0 - 1).center(MAST_X, 0).circle(BORE / 2).extrude(collar_h - roof + 1))
    body = body.cut(cq.Workplane("XY").workplane(offset=z0 - 1).center(MAST_X - SLEEVE_OD / 2 - 6, 0)
                    .rect(SLEEVE_OD / 2 + 14, 2.0).extrude(collar_h - 8 + 1))
    bx = MAST_X - SLEEVE_OD / 2 - ear_w / 2 + 1
    for z in (z0 + 9, z0 + 24):
        body = body.cut(cq.Workplane("XZ", origin=(0, 20, 0)).center(bx, z).circle(1.7).extrude(40))
        body = body.cut(cq.Workplane("XZ", origin=(0, -ear_t - 1 + 2.6, 0)).center(bx, z).polygon(6, 6.4).extrude(5))
        body = body.cut(cq.Workplane("XZ", origin=(0, ear_t + 1 - 3.0, 0)).center(bx, z).circle(3.1).extrude(-5))
    # pivot hole (M3 x 25 + nyloc nut)
    body = body.cut(cq.Workplane("XZ", origin=(0, 30, 0)).center(MAST_X, collar_top + PIVOT_UP).circle(1.7).extrude(60))
    return body


def platform() -> cq.Workplane:
    """Tilting platform: the C920's 1/4"-20 tripod thread screws onto it from below."""
    collar_top = TOP_Z - 24.0
    pivot_z = collar_top + PIVOT_UP
    plate = (cq.Workplane("XY").workplane(offset=TOP_Z - 5).center(MAST_X + 6, 0).rect(44, 36).extrude(5)
             .edges("|Z").fillet(6).faces(">Z").edges().chamfer(0.8))
    tongue = (cq.Workplane("XZ", origin=(0, 6.8, 0)).center(MAST_X, pivot_z).circle(7.5).extrude(13.6))
    tongue = tongue.union(cq.Workplane("XY").workplane(offset=pivot_z).center(MAST_X, 0).rect(15, 13.6).extrude(TOP_Z - 5 - pivot_z))
    body = plate.union(tongue)
    body = body.cut(cq.Workplane("XZ", origin=(0, 30, 0)).center(MAST_X, pivot_z).circle(1.7).extrude(60))
    # 1/4"-20 clearance hole, in front of the pivot so the screw head clears the tongue
    body = body.cut(cq.Workplane("XY").workplane(offset=TOP_Z - 6).center(MAST_X + 18, 0).circle(3.4).extrude(8))
    return body


def test_ring() -> cq.Workplane:
    """Print this first (a few minutes): it must slide onto the tube snugly. Change FIT if not."""
    return cq.Workplane("XY").circle(SLEEVE_OD / 2).circle(BORE / 2).extrude(8)


def cable_clip() -> cq.Workplane:
    """Snap-on clip that holds the C920 USB cable against the tube (print 4)."""
    ring = cq.Workplane("XY").circle(BORE / 2 + 2.4).circle(BORE / 2).extrude(8)
    ring = ring.cut(cq.Workplane("XY").center(BORE / 2, 0).rect(8, BORE * 0.62).extrude(10))   # snap opening
    loop = cq.Workplane("XY").center(-(BORE / 2 + 2.4 + 3), 0).circle(5.2).circle(2.6).extrude(8)
    return ring.union(loop)


PARTS = {"lidar-rack_v2": rack, "c920-head_v2": head, "c920-platform_v2": platform,
         "tube-test-ring_v2": test_ring, "cable-clip_v2": cable_clip}

if __name__ == "__main__":
    for name, fn in PARTS.items():
        shape = fn()
        cq.exporters.export(shape, str(OUT / f"{name}.step"))
        cq.exporters.export(shape, str(OUT / f"{name}.stl"), tolerance=0.05, angularTolerance=0.1)
        print("wrote", name)
