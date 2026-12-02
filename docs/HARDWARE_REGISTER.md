# Hardware register

**Last updated:** 2026-11-30.

Only manufacturer- or datasheet-confirmed figures go in "Confirmed specs"; cite
RESEARCH_INDEX tags. Integration status: NOT ORDERED / ORDERED / RECEIVED /
DRIVER RUNNING / CALIBRATED / ON ROVER.

| Component | Confirmed specs | ROS 2 driver | Interface | Power | Integration status |
| --- | --- | --- | --- | --- | --- |
| Rover base | University-built 4-wheel rover (skid-steer); **12 V DC motors** x4 (student, 2026-11-09); **no encoders** (decisions #10). Battery: **4S LiPo, XT60** chosen (decisions #41; not yet bought). Motor stall current, mass, mounting/CAD: UNKNOWN | `merz_base` `pca9685` backend (decisions #35/#36) | 2x Waveshare Motor Driver HAT over I2C | 12 V motors; bench: mains 12 V supply (student, 2026-11-09). Planned: 4S LiPo -> fused 12 V motor lane via E-stop (decisions #41) | RECEIVED 2026-11-09; motors driven by ROS with wheels lifted 2026-11-19; not yet on battery or on the floor |
| NVIDIA Jetson Orin Nano | **Orin Nano 8 GB Developer Kit**. Measured 2026-11-10: **L4T R36.4.7** (JetPack 6.2.x series; GCID 42132812, built 18 Sep 2025), **Ubuntu 22.04.5 LTS**. Firmware was already JetPack 6-compatible (JetPack 6 SD image booted directly) [H6]. Power mode: MAXN SUPER (student to confirm `nvpmodel -q`). CUDA/TensorRT versions: record (`dpkg -l \| grep -E "nvidia-jetpack\|tensorrt"`). Note: distro-decision planned L4T 36.5.x (6.2.3); 36.4.7 is what the SD image gave (OPEN_ISSUES #27) | - | - | dev-kit 19 V adapter (bench) | RECEIVED 2026-11-09; flashed (microSD), ROS 2 Humble installed 2026-11-10 |
| SLAMTEC RPLIDAR S2 | 0.05-30 m (90% reflect.), 0.05-10 m (10% reflect.); 10 Hz scan; 32 kHz sampling; ±30 mm accuracy [H1] | `sllidar_ros2` (SLAMTEC), source build (not in rosdistro); repo config `lidar_s2.yaml`, `lidar_model:=s2` (decisions #33); apt fallback `rplidar_ros` has `rplidar_s2_launch.py` [S26, S28] | UART 1 Mbaud via USB adapter board [H1]. Measured 2026-11-30: adapter CP210x `10c4:ea60` on `/dev/ttyUSB0` (same ID as the C1, OPEN_ISSUES #31); FW 1.02, HW rev 18, S/N C450E18DC9E692D1BB9592F646F14A6B | 5 V; startup current up to 1.5 A, ~0.5 A running [H1]. Adapter data lead + extra power lead into Jetson USB-A ports | RECEIVED 2026-11-25; DRIVER RUNNING 2026-11-30 (driver's `sllidar_s2_launch.py`, DenseBoost 32 kHz, `/scan` 10.01 Hz, health OK). 1 m check, repo launch and bench bag still to do |
| Intel RealSense D455 | Ideal depth range 0.6-6 m; min-Z ~0.52 m; <2% error at 4 m; depth FOV 87°x58°; BMI055 IMU [H2] | librealsense v2.59.1 (RSUSB source build) + realsense-ros 4.59.1 (decisions #21). Firmware: record it; never below 5.13.0.50. IMU on JetPack 6: known risk (OPEN_ISSUES #22) | USB-C 3.1 Gen 1 | USB bus powered; use powered hub [H3] | ORDERED - not yet arrived (2026-11-30) |
| Intel RealSense D435i (**on loan from Dr Wright**, until the D455 arrives) | Same SDK, driver and BMI055 IMU as the D455; shorter range (ideal ~0.3-3 m) - not for O4/O8 results. S/N 844212071147, firmware 5.10.13 (below the 5.13.0.50 floor, OPEN_ISSUES #32) | librealsense v2.58.4 + realsense-ros 4.58.4, source builds (logbook 2026-11-30) | USB-C; enumerated at **USB 2.1** (PID 0x0AD6, 480M) -> no IMU. Needs a USB 3 C-to-A cable into a USB-A port | USB bus powered | ON LOAN 2026-11-30; DRIVER RUNNING on USB 2 only; IMU test (decisions #22) blocked on the cable |
| Logitech C920 | 1080p, autofocus (vendor) | `usb_cam` or `v4l2_camera` | USB 2.0 UVC | USB bus powered | RECEIVED 2026-11-09; DRIVER RUNNING on Jetson 2026-11-10 (student report; USB ID and rate to log) |
| SLAMTEC RPLIDAR C1 (**temporary**, until the S2 is the default) | 12 m (70% reflect.), 0.05 m blind range, 10 Hz, 5 kHz sampling, 0.72°, ±30 mm [H4] | `sllidar_ros2`; repo config `lidar_c1.yaml` (460800 baud, Standard), `lidar.launch.py lidar_model:=c1` (default) [H7] (decisions #33) | TTL UART via USB adapter; USB IDs: record (`udevadm info`) | 5 V, ~230 mA [H4] | RECEIVED 2026-11-09; DRIVER RUNNING on Jetson 2026-11-10 (student report; rate and 1 m check to log) |
| Waveshare Motor Driver HAT x2 | PCA9685 PWM + TB6612FNG dual H-bridge, 2 motors each, VIN 6-12 V, I2C address by 5 jumpers [H5]. Per-channel current: not stated by Waveshare | `merz_base` `pca9685` backend (decisions #35/#36), IMPLEMENTED; drove the motors 2026-11-19 (lifted) | I2C, jumper-wired to the Jetson header: **SDA pin 3, SCL pin 5, GND pin 6 only** (decisions #34). Channels: motor A = PWMA 0, AIN1 1, AIN2 2; motor B = PWMB 5, BIN1 3, BIN2 4 [H5]. Logic 3.3 V made on the HAT from VIN | Bench: student's 12 V supply. Planned: 12 V motor lane via E-stop (decisions #29, #41) | RECEIVED 2026-11-09; I2C addresses **0x40, 0x41** (student, 2026-11-16); wheel map (confirmed 2026-11-19, decisions #36): **0x40 A = RL, 0x40 B = FL, 0x41 A = FR, 0x41 B = RR** (0x40 left side, 0x41 right side); "+" = forward on all four (16 Nov). Bench, wheels lifted: starts turning at ~15% duty (10%: 2 of 4); 13 turns/10 s at 30% with 8 cm wheels = 0.33 m/s |
| Power board (stripboard) + 4S LiPo | 4S LiPo with XT60; F1/SW1 on the wires; two fused 12 V lanes with Pololu D36V50F12 regulators (Jetson, motors via E-stop); no 5 V lane (decisions #37, #41) | - | - | Battery | DESIGNED (PROPOSED); parts not yet bought; fuse values wait for the stall current (OPEN_ISSUES #28) |
| Powered USB 3.0 hub (4-port) | - | - | USB 3.0 | mains/rover supply | ORDERED by supervisor (Nov 2026; received? student to confirm). Not needed in the current power plan: USB devices run from the Jetson's ports (decisions #41) |
| NVMe SSD 256 GB+ | - | - | M.2 | - | ORDERED by supervisor (Nov 2026; delivery date TBC) |
| Wireless gamepad | Sony DualSense (PS5). `/joy` (2026-11-19): axes 0 LX, 1 LY, 2 RX, 3 L2, 4 R2, 5 RY, 6-7 d-pad; button 4 L1 | `joy` + `teleop_twist_joy` (`teleop.yaml`: L1 deadman, LY forward, RX turn) | USB-C cable or Bluetooth (paired and trusted 2026-11-19) | - | OWNED; teleop working (USB and Bluetooth) 2026-11-19 |
| Mast + 3D-printed mounts | camera at ~1.5 m | - | - | - | Mast OWNED (2026-11-09), outside diameter to measure (20 mm assumed). LIDAR rack + mast head DESIGNED 2026-12-02 (`hardware/cad/mounts/`, decisions #43), not printed |
| Calibration checkerboard | - | `camera_calibration` | - | - | OWNED by student (2026-11-09) |
| Laser distance meter | 40 m+ | - | - | battery | ORDERED by supervisor (Nov 2026; delivery date TBC) |

## CAD models (for mount design)
Collected by the student by 2026-12-01; stored on the student's laptop. All are PLANNED inputs to the mount design; none is checked against the real part yet.
GrabCAD Community models are uploaded by users, not by the manufacturer: check the key dimensions (overall size, mounting
holes, thread, optical centre) against the real part or the manufacturer's datasheet drawing before printing a mount.

| Part | Source | Notes |
| --- | --- | --- |
| Rover base plate | Dr Wright (supervisor) | The university rover's own CAD |
| Waveshare Motor Driver HAT | Dr Wright (supervisor) | |
| RPLIDAR S2 | GrabCAD: "RP LIDAR S2 Slamtec", https://grabcad.com/library/rp-lidar-s2-slamtec-2 | |
| Jetson Orin Nano Developer Kit | GrabCAD: "Jetson Orin Nano Simplified", https://grabcad.com/library/jetson-orin-nano-simplified-1 | Simplified model: outline and mounting holes only, as the name says |
| RealSense D455 | GrabCAD: "INTEL REALSENSE DEPTH CAMERA D455", https://grabcad.com/library/intel-realsense-depth-camera-d455-1 | The borrowed D435i is a different size; a bracket on the 1/4-20 thread suits both |
| Logitech C920 | GrabCAD: "Logitech HD Pro Webcam C920", https://grabcad.com/library/logitech-hd-pro-webcam-c920-1 | |

Still to record for each GrabCAD model: author (uploader) name and the date accessed, so CAD renders in the poster and report
can be credited (IEEE style: author, "title," GrabCAD Community Library, [Online]. Available: URL. Accessed: date). The files
are kept on the student's laptop in `hardware/cad/third_party/` (ignored by git; the student's own mount
designs go in `hardware/cad/mounts/`, which is in git; 2026-12-01).

## Notes
- 2026-12-01: CAD models collected (rover plate and HAT from Dr Wright; S2, Jetson, D455, C920 from GrabCAD); see "CAD models" above.
- 2026-11-02: supervisor ordered everything on `Rover_Parts_List.xlsx`; delivery expected within a few days, rover arriving with the parts. Rover CAD to be shared by supervisor (for mount design). Gamepad, mast,
  mounts, checkerboard and QR posters were not on that list.
- Proposal Table 2 says D455 range "0.4-6 m"; Intel lists **0.6-6 m** ideal
  range (one distributor says 0.4 m). Use 0.6-6 m in submissions [H2].
- Powered hub on a moving rover would need a DC supply from the rover battery, not mains. Current plan (decisions #41): no hub unless the S2 or another USB device drops out.
- Jetson power modes (JetPack 6.2, 8 GB): 15 W, 25 W, MAXN SUPER (4 GB: 10 W, 25 W, MAXN SUPER) [S15]. Record the power mode with every rate/FPS measurement.
- [S..] tags refer to the source table in `docs/research/distro-decision.md` §7.
- 2026-11-09: received Jetson Orin Nano 8 GB Dev Kit, rover, C920, RPLIDAR C1 (stand-in) and 2x Waveshare Motor Driver HAT. D455 and S2 on the way. Hub, NVMe and laser meter: student to confirm whether received.
- 2026-11-25: RPLIDAR S2 received; Dr Wright lent a RealSense D435i until the D455 arrives.
- 2026-11-30: S2 running on the Jetson; D435i running on USB 2 only (logbook 2026-11-30). Hub, NVMe and laser meter: still to confirm whether received.
- 2026-11-10: the Jetson user is `moe`, not `merz` as `hardware-arrival-plan.md` §3.1 assumed; `merz_perception/config/perception.yaml` paths use `/home/merz/` (OPEN_ISSUES #26).
