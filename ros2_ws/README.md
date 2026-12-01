# Merz Mapper ROS 2 workspace

**Status: IMPLEMENTED; builds on the Jetson.** The code was first written on a Windows laptop with no ROS 2, then checked in
the cloud on ROS 2 Humble (RoboStack, 2026-11-04, `docs/archive/build-progress.md`). On 2026-11-10 the whole workspace
(our 8 packages + the third-party source packages) built on the Jetson with apt Humble, and `colcon test` passed for our
packages (one test-path fix, PR #20). Run on hardware so far: LIDAR, C920, teleop, `merz_base` (`pca9685`, wheels lifted)
and a hand-moved practice map (`docs/MERZ_MAPPER_STATE.md`).

**Platform:** ROS 2 Humble (desktop), Ubuntu 22.04.5, JetPack 6.2.x / L4T R36.4.7 on the Jetson Orin Nano (decisions #32). The full step-by-step
procedure is in `docs/runbooks/build-guide.md`.

## Packages
| Package | Purpose | Type |
| --- | --- | --- |
| `merz_interfaces` | `Detection`, `SignReading`, `Landmark` messages and their arrays | ament_cmake |
| `merz_description` | URDF/xacro; sensor poses in `config/sensor_poses.yaml` | ament_cmake |
| `merz_bringup` | Sensor drivers, teleop, EKF, SLAM, Nav2 config, top-level launch files | ament_python |
| `merz_perception` | YOLO detector and door-sign reader | ament_python |
| `merz_semantic_map` | Landmark localisation and the SQLite database | ament_python |
| `merz_exploration` | Frontier exploration, access zones, junction photos, mission end | ament_python |
| `merz_base` | `/cmd_vel` to motors (`pca9685` backend for the rover's Waveshare HATs), with a command timeout | ament_python |
| `merz_sim` | Gazebo simulation of the rover and a made-up floor, for SLAM, Nav2 and exploration (built, never launched; optional) | ament_python |

## Design rule
Every package keeps its logic in plain Python modules with no `rclpy` import, and wraps them in a thin
`*_node.py`. The logic can therefore be unit-tested on Windows, and the nodes contain only ROS plumbing.

## Build (on the Jetson)
```bash
cd ~/merz-mapper/ros2_ws
vcs import src < merz.repos                                  # sllidar_ros2, rf2o, m-explore-ros2
rosdep install --from-paths src --ignore-src -r -y
pip install -r requirements.txt
colcon build --symlink-install
source install/setup.bash
colcon test && colcon test-result --verbose                  # includes the ROS-only tests
```
Source `/opt/ros/humble/setup.bash` first. Put it in `~/.bashrc` once it works.

## Run the unit tests on Windows
From the repository root:
```powershell
py -3.12 -m venv .venv
.venv\Scripts\python -m pip install -r requirements-dev.txt
.venv\Scripts\python -m pytest
```
ROS-only tests skip themselves on Windows. A skip is not a pass: they still need running on the Jetson.
