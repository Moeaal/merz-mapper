# Merz Mapper - current state

> Read this first in every new chat. Update it at the end of significant work. Keep it to the **current** position;
> older detail goes to `docs/archive/` (November history: [`archive/state-history-2026-11.md`](archive/state-history-2026-11.md)).
> Status words: **CONFIRMED** (verified/agreed), **IMPLEMENTED** (code in repo),
> **TESTED** (measured result logged), **PLANNED** (in proposal), **PROPOSED**
> (suggested, not agreed), **UNKNOWN**.

**Last updated:** 2026-12-02 | **Phase:** Hardware bring-up (pre-O1), plan week 4 of 6 before G1 (18 Dec)

## Where things stand (30 Nov 2026)
**Platform (Jetson Orin Nano 8 GB):** JetPack 6.2.x / L4T R36.4.7, Ubuntu 22.04.5, ROS 2 Humble desktop (decisions #32).
Whole workspace built with `colcon build`; `colcon test` passes for our packages (2026-11-10, PR #20). Root is still on the
microSD; NVMe not used yet.

| Part | Status | Evidence |
| --- | --- | --- |
| RPLIDAR C1 (stand-in) | DRIVER RUNNING: `/scan` 10.0 Hz; repo launch `lidar.launch.py` (default `lidar_model:=c1`) | Logbook 2026-11-10, bench bags 10 and 19 Nov |
| RPLIDAR S2 | RECEIVED 25 Nov; DRIVER RUNNING 30 Nov (driver's `sllidar_s2_launch.py`, DenseBoost, `/scan` 10.01 Hz, health OK). Still to do: 1 m check, repo launch with `lidar_model:=s2`, bench bag. Making S2 the default is PROPOSED (student to approve, decisions #33) | Logbook 2026-11-30 |
| RealSense D455 | ORDERED, not arrived | - |
| RealSense D435i (on loan from Dr Wright) | librealsense v2.58.4 + realsense-ros 4.58.4 run, but the camera enumerates at **USB 2.1** -> no IMU. Needs a USB 3 C-to-A cable into a Jetson USB-A port | Logbook 2026-11-30 |
| Logitech C920 | DRIVER RUNNING (`c920.launch.py`); rate and USB ID not yet logged | Logbook 2026-11-10 |
| Motors (2x Waveshare HAT, PCA9685) | ROS drives them: `base_node backend:=pca9685`, forward/turn/timeout correct, **wheels lifted**. Wheel map and min-duty model in decisions #36 | Logbook 2026-11-16, 2026-11-19 |
| Gamepad (DualSense, Bluetooth) | Teleop works; link-loss stop TESTED (lifted) = safety review R2 | Logbook 2026-11-19 |
| Mapping pipeline | Practice map, rover moved by hand on the bench (C1, rf2o, EKF without IMU, SLAM Toolbox): pipeline works; not the O1 map. EKF output 5.7 Hz (OPEN_ISSUES #30) | Logbook 2026-11-19 |
| Power | Battery chosen: **4S LiPo, XT60** (decisions #41). Stripboard power board designed (two fused 12 V lanes, no 5 V lane): PROPOSED, **not bought or built**. Bench still runs from mains | decisions #37, #41 |
| Mounts | **Mast rack v2 DESIGNED** (student's v1 legs + LIDAR rack; aluminium tube behind the LIDAR; tilting C920 head; decisions #43), not printed. Still to confirm: tube OD (20 mm assumed), S2 hole pattern (export the S2 STEP). Jetson/HAT/battery/D455 mounts not designed yet. CAD models collected (rover plate + HAT from Dr Wright; S2, Jetson, D455, C920 from GrabCAD; sources in HARDWARE_REGISTER). LIDAR to stay low with the mast behind it (decisions #42) | HARDWARE_REGISTER "CAD models" |
| Door signs (O3) | 87 photos of 11 floor-9 doors + `signs.csv` (local only, not in git). Room ID = C-code `C\d{3}` (#39); names kept (#40). OCR not yet scored on them | Logbook 2026-11-25 |

**Software:** everything in `ros2_ws`, `perception/`, `tools/` and `web/` is IMPLEMENTED. Unit tests (laptop, 2026-11-30):
516 passed + 4 skipped at the repo root, 34 passed in `perception/`. Only the parts in the table above have run on
hardware. Website frozen until O1 (robot first), apart from the sign-name change on 25 Nov (decisions #40).

## Progress against the plan (30 Nov, `docs/planning/hardware-arrival-plan.md`)
- **Done:** week 2 (Jetson, ROS 2, workspace); most of week 3 (C1, S2 driver, C920, bench bags); motors, teleop and the
  link-loss test from week 4; a practice map.
- **Behind:** mounts (week 3), power for the moving rig and sensors fitted (week 4), udev rules and the D455/IMU test.
  The 1-1.5 week lead from 19 Nov has mostly gone into the power design. **G1 is still reachable**, but the rover must be
  battery-powered and mounted by about **11 Dec** for the first real map.
- **Proposal deviations (all logged, none changes an objective):** C1 used until the S2 is the default (#33); no wheel
  encoders, scan-matching odometry (#10); D435i as a temporary D455 stand-in (bring-up and IMU test only, not O4/O8
  results); website frozen until O1.

## Settled by the student - do NOT raise again
(2026-11-09. The student owns engineering choices; only bring to the supervisor what truly needs him.)
- **No wheel encoders** (decisions #10). Only if the D455 IMU or scan matching fails in practice will wheel encoders be requested (decisions #22, OPEN_ISSUES #17, #22).
- **OS / JetPack / ROS 2 distro is the student's choice**, made and solved at bring-up. Not a supervisor question.
- **Testing in Merz Court is allowed** (university-supervised project).
- **No floor plan needed.** O2 wall check uses laser-meter measurements (OPEN_ISSUES #14).
- **No extra PC.** Development happens on the Jetson; the simulation is optional.
- **Gamepad, mast, checkerboard, QR posters: already owned.**
- **Battery: 4S LiPo with XT60** (decided, Nov 2026; decisions #41). Bench power from mains until the power board is built.
- **No 5 V converter:** the USB devices run from the Jetson's own ports; add one only if the S2 fails to spin up or a device drops out (#41).
- **LIDAR stays low**, not above the 1.5 m sign-camera mast (#42).
- Focus advice on **what can be done now**, not on future hardware questions.

## Key dates
| What | Date | Notes |
| --- | --- | --- |
| D1 proposal | Fri 13 Nov 2026, 14:00 | **Submitted** (student, 2026-11-05) |
| G1 / O1 sensors + first manual map | Fri 18 Dec 2026 | last working day before leave |
| Leave (unavailable) | 19 Dec 2026 - ~4 Feb 2027 | |
| D2 poster | 23 Feb 2027 | a Tuesday; slides say "Friday" - confirm |
| O2-O8, G2-G4 | 5 Mar - 7 May 2027 | see proposal Table 1 |
| D3 demo, D4 report | May 2027 | TBC |

## Immediate next tasks (to G1, 18 Dec)
1. **USB 3 cable** (USB-C to USB-A, 5 Gbps, <= 1 m) -> D435i on a Jetson USB-A port, `lsusb -t` shows 5000M -> **IMU go/no-go**
   (decisions #22, OPEN_ISSUES #22). This is the biggest software risk left.
2. **S2:** 1 m wall check with the laser meter, repo launch `lidar_model:=s2`, 2-min bench bag. Then decide whether S2 becomes
   the default (#33) and write udev rules that tell the C1 and S2 apart (same CP210x ID, OPEN_ISSUES #31).
3. **Power (blocks every floor test):** measure motor stall current (OPEN_ISSUES #28), confirm fuse values, order the parts on
   the power-board list, build and check the board (decisions #37, #41). Confirm LiPo charging/storage rules (OPEN_ISSUES #29).
4. **Mounts:** LIDAR low with the mast behind it (#42), D435i/D455 bracket on the 1/4-20 thread, Jetson + HATs + battery.
   Measure sensor poses into `merz_description/config/sensor_poses.yaml` and the footprint into `nav2.yaml`.
5. **O1 checklist gaps** (`docs/runbooks/o1-checklist.md`): NVMe as data drive, versions/power mode/USB autosuspend log, TF
   `view_frames`, C920 rate, all sensors together for 20 min.
6. **First real map** on the floor (pushed or driven), bag that replays: aim **Fri 11 Dec**, latest Fri 18 Dec.
7. Paperwork: hours and reflection in logbook entries 2026-10-30 to 2026-11-30; minutes for the 23 Nov meeting with
   Dr Wright (no file yet); first OCR score on the real sign photos (`perception/run.py` + `score_ocr.py`) if time allows.

## Active blockers
- **Rover not self-contained** (mains, breadboard, bench supply): blocks every floor test. Needs the power board (#37, #41),
  wiring off the breadboard and mounts (CAD models now in hand).
- **No IMU yet:** D455 not arrived; D435i stuck on USB 2 until the cable arrives.
- Motor stall current unknown: needed for fuse values before the board is built (OPEN_ISSUES #28).
- Watch: D455/D435i IMU on JetPack 6 (#22); L4T 36.4.7 vs planned 36.5.2 (#27); D435i firmware 5.10.13 is below the
  5.13.0.50 minimum in decisions #21 (OPEN_ISSUES #32).

## Memory files
`docs/INDEX.md` (all docs by category) | `docs/decisions.md` (engineering decisions) | `docs/HARDWARE_REGISTER.md` | `docs/SOFTWARE_ARCHITECTURE.md` | `docs/OPEN_ISSUES.md` | `docs/RESEARCH_INDEX.md` | `docs/logbook/` | `docs/meetings/` | `docs/runbooks/o1-checklist.md` (what is left for G1) | `docs/runbooks/build-guide.md` (hardware procedure) | `docs/planning/hardware-arrival-plan.md` (week-by-week timeline) | `docs/planning/experiments.md` | `docs/software/database-schema.md` | `docs/archive/` (finished plans and history)
