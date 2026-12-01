# Merz Mapper

**An autonomous rover that maps a floor of Merz Court, labels its rooms and landmarks, and records which rooms can be
reached from each entrance.** EEE3094 individual project, Newcastle University. The robot is the main contribution; the
website is only a demonstrator of the robot's data.

![Unit tests](https://img.shields.io/badge/unit%20tests-550%20passed%2C%204%20skipped-2ea44f)
![Hardware](https://img.shields.io/badge/hardware-bench%20bring--up-orange)
![ROS 2](https://img.shields.io/badge/ROS%202-Humble-22314E)
![Python](https://img.shields.io/badge/python-3.12-3776AB)
[![Website deploy](https://github.com/Moeaal/merz-mapper/actions/workflows/pages.yml/badge.svg)](https://github.com/Moeaal/merz-mapper/actions/workflows/pages.yml)

Student: Mohammed Abdulaal | Supervisor: Dr Nick Wright

## Status (30 Nov 2026)
**Hardware bring-up, before G1 (first manual map, 18 Dec 2026).** The Jetson runs ROS 2 Humble and builds the whole
workspace; the LIDARs, C920, motors (wheels lifted) and gamepad work on the bench, and a practice map has been made by
hand. The rover is not yet battery-powered or mounted, the D455 has not arrived, and no objective O1-O8 is met yet.
Details: [`docs/MERZ_MAPPER_STATE.md`](docs/MERZ_MAPPER_STATE.md).

| Part | Status | Evidence so far |
| --- | --- | --- |
| Jetson platform | JetPack 6.2.x, Ubuntu 22.04, ROS 2 Humble; workspace builds | Logbook 2026-11-10 ([`decisions.md`](docs/decisions.md) #32) |
| ROS 2 packages (`ros2_ws/src`) | IMPLEMENTED; parts run on hardware (LIDAR, C920, teleop, `merz_base`, SLAM pipeline) | Logbook 2026-11-10 to 2026-11-30 |
| Sensors | C1 and S2 LIDAR, C920 running; D435i (on loan) only on USB 2 so far; D455 not arrived | Logbook 2026-11-30 |
| Motors and gamepad | Driven by ROS with the wheels lifted; link-loss stop passed | Logbook 2026-11-19 |
| Power and mounts | Battery chosen (4S LiPo); power board designed, not built; mounts not designed | [`decisions.md`](docs/decisions.md) #41, #42 |
| Gazebo simulation (`merz_sim`) | IMPLEMENTED; builds, never launched (optional) | Unit tests |
| Sign-reading prototype (`perception/`) | PROPOSED prototype; real door-sign photos collected, not yet scored | Unit tests; logbook 2026-11-25 |
| Evaluation scripts (`tools/eval`) | IMPLEMENTED | Synthetic data only |
| Website demonstrator (`web/`) | IMPLEMENTED, frozen until O1 | pytest + headless browser, synthetic run only |
| Experiments O1-O8 | PLANNED | [`experiments.md`](docs/planning/experiments.md); none run |

## Architecture
```mermaid
flowchart LR
  S["Sensors<br/>RPLIDAR S2, RealSense D455,<br/>Logitech C920, gamepad"] --> J["ROS 2 on the Jetson Orin Nano<br/>SLAM Toolbox, EKF, Nav2,<br/>exploration, YOLO + OCR"]
  J --> M["Motors<br/>(merz_base)"]
  J --> D[("SQLite building database<br/>rooms, landmarks, access zones")]
  D --> W["Website demonstrator<br/>QR wayfinding (web/)"]
```

## Start here
- [`docs/MERZ_MAPPER_STATE.md`](docs/MERZ_MAPPER_STATE.md): current phase, next tasks, blockers (read first)
- [`docs/INDEX.md`](docs/INDEX.md): every document, by category
- [`docs/runbooks/o1-checklist.md`](docs/runbooks/o1-checklist.md): what is left for the first manual map (G1, 18 Dec 2026)
- [`ros2_ws/README.md`](ros2_ws/README.md): the robot code

## Folders
| Folder | What is in it |
| --- | --- |
| [`ros2_ws/`](ros2_ws/) | ROS 2 workspace: the robot (8 packages, including the `merz_sim` simulation) |
| [`perception/`](perception/) | PROPOSED door-sign reading and YOLO training prototype (O3) |
| [`tools/`](tools/) | Evaluation scripts (O2-O8), motor bench test, rosbag frame extraction, website import/export, synthetic run |
| [`web/`](web/) | Demonstrator website: FastAPI, frontend source, built site, sample data |
| [`docs/`](docs/) | Project memory, plans, runbooks, research, logbook and meeting minutes |
| [`report/`](report/) | Poster (D2) and report (D4) drafts (not started yet) |
| [`data/`](data/) | Rosbags, maps and photos: local only, never committed |
| [`hardware/cad/`](hardware/cad/) | Mount designs (`mounts/`, in git); third-party CAD (`third_party/`, local only) |
| [`.claude/`](.claude/), [`.github/`](.github/) | Shared Claude Code settings; the GitHub Pages deploy workflow |

## Quick start (laptop, no ROS needed)
```bash
python -m venv .venv && . .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements-dev.txt
python -m pytest                                  # unit tests; ROS-only tests skip themselves
(cd perception && python -m pytest)               # sign-reading prototype (needs perception/requirements.txt)
python -m uvicorn app.main:app --app-dir web      # website on http://localhost:8000
```
On the Jetson: [`docs/runbooks/jetson-bringup.md`](docs/runbooks/jetson-bringup.md), then
[`docs/runbooks/build-guide.md`](docs/runbooks/build-guide.md).
