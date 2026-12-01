# CAD

CAD for the rover's mounts (LIDAR, mast, cameras, Jetson, HATs, battery). Mount positions follow decisions #42 (LIDAR
low, mast directly behind it).

| Folder | What goes in it | In git? |
| --- | --- | --- |
| [`mounts/`](mounts/) | **The student's own designs:** the editable source file (e.g. `.f3d`, `.SLDPRT`, `.FCStd`) **and** the `.stl` that was printed, one pair per part | Yes |
| [`third_party/`](third_party/) | CAD from other people: the rover base plate and Waveshare HAT from Dr Wright, and the GrabCAD models of the RPLIDAR S2, Jetson Orin Nano, RealSense D455 and C920 | **No**: local only |

**Why `third_party/` stays out of git:** this repository is public. The rover CAD belongs to the university (ask
Dr Wright before publishing it), and the GrabCAD models were uploaded by other people, so the repo links to them instead
of copying them. Sources and links: [`docs/HARDWARE_REGISTER.md`](../../docs/HARDWARE_REGISTER.md) ("CAD models").
`third_party/` exists only on the laptop, so back it up (e.g. OneDrive).

## Naming in `mounts/`
`<part>_v<n>.<ext>`, e.g. `lidar-mount_v1.f3d` + `lidar-mount_v1.stl`. Keep old versions that were printed; note in the
logbook what changed and why. Keep each file well under 50 MB (GitHub warns at 50 MB and refuses 100 MB).

## Before printing a mount
Check the key dimensions of the GrabCAD model (overall size, mounting holes, thread, optical centre) against the real
part or the manufacturer's drawing: community models can be wrong. After fitting, measure the sensor positions into
`ros2_ws/src/merz_description/config/sensor_poses.yaml`.
