# merz_base

**Status: IMPLEMENTED; the `pca9685` backend has driven the rover's motors with the wheels lifted** (forward, turn on the
spot, command timeout and gamepad teleop correct; logbook 2026-11-19). It has **not yet driven on the floor**, and the speed
values are lifted-wheel estimates. Passing unit tests do not show the rover is safe to drive.

Takes `/cmd_vel_mux` and drives the motors.

## Choosing a backend
Set `backend` in `config/base.yaml`, or on the command line. The default is `mock`, so nothing moves until a real backend
is chosen on purpose: `ros2 launch merz_base base.launch.py backend:=pca9685`.
| Backend | Use when | Status |
| --- | --- | --- |
| `pca9685` | **The rover:** 2x Waveshare Motor Driver HAT (PCA9685 + TB6612FNG) on I2C bus 7, 0x40 = left side, 0x41 = right side (decisions #35, #36) | Wheel map, min duty (0.15) and duty cap (0.5) set from the bench test; re-measure `full_speed_m_s`, `min_duty` and `track_width_m` on the floor |
| `serial` | A motor controller board with a text command protocol | Not used on this rover; values are placeholders |
| `gpio` | Bare H-bridge on Jetson GPIO PWM | Not used on this rover; pins are placeholders |
| `mock` | Tests, and running the stack with no motors | Default |

## Safety behaviour
- **Command timeout:** no command for `command_timeout_s` stops the motors immediately, using the monotonic clock rather
  than ROS time, so that a stopped ROS clock cannot defeat it.
- **Limits:** commands are clamped to the speed limits, and acceleration is limited in both directions.
- **Bad input:** NaN and infinity are ignored, and so count towards the timeout.
- **Shutdown:** Ctrl-C stops the motors before exit.

**What this does not cover:** if the process or Jetson dies outright, nothing sends a stop, and the PCA9685 keeps its last
PWM output (Waveshare manual; decisions #29, #34). The physical stop is the latching E-stop on the motor lane of the power
board (decisions #41, not built yet); keep a power cut within reach until then. Test each behaviour above on the floor,
using the checklist in `merz_bringup`.

## Still to do on the floor
1. Repeat forward, turn and timeout with the wheels on the floor, then the gamepad link-loss test (safety review R2).
2. Measure `full_speed_m_s` and the floor `pca9685_min_duty`; raise `pca9685_max_duty` only after that.
3. Identify the effective `track_width_m` from fixed turns (skid-steer). Positive yaw must turn **left** (REP 103).

## Unit tests that pass on Windows
`test/test_base_core.py`: kinematics, limits, acceleration ramp, timeout stop, bad input, shutdown, serial output format with a
fake port, GPIO pin logic with a fake `Jetson.GPIO`, and the PCA9685 backend with a fake I2C bus. Real hardware is not
covered by unit tests; the `pca9685` backend was checked on the bench instead (logbook 2026-11-16, 2026-11-19).
