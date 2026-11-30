<div align="center">

# TortoiseBot — ROS 2 Autonomous Navigation

**A physical mobile-robot implementation supported by ROS 2 navigation workflows and simulation demonstrations.**

![ROS 2](https://img.shields.io/badge/ROS_2-Galactic-22314E?style=flat&logo=ros)
![Platform](https://img.shields.io/badge/Platform-Raspberry_Pi-red?style=flat&logo=raspberrypi)
![Sensor](https://img.shields.io/badge/LiDAR-YDLIDAR_X2-00A6C8?style=flat)
![Status](https://img.shields.io/badge/Project-Implemented-success?style=flat)

</div>

## Project overview

This project documents the development and demonstration of a physical TortoiseBot mobile robot using ROS 2. The work focuses on mobile-robot navigation, mapping, goal-based movement, and obstacle-aware operation. A demonstration recording is included in [`media/tortoisebot_demo.mp4`](media/tortoisebot_demo.mp4).

## Robot and software

| Component | Project setup |
|---|---|
| Robot platform | TortoiseBot physical mobile robot |
| On-board computer | Raspberry Pi |
| Middleware | ROS 2 Galactic |
| Range sensor | YDLIDAR X2 |
| Mapping | Cartographer SLAM |
| Navigation | Nav2 |
| Visualization and goal setting | RViz2 |

## Implemented workflow

1. Bring up the physical robot and its ROS 2 sensor/drive nodes.
2. Use LiDAR data for environment perception.
3. Build an occupancy map with Cartographer SLAM.
4. Save the generated map for later use.
5. Launch Nav2 with the saved map and initialize the robot pose.
6. Send navigation goals through RViz2 and monitor the robot's movement.
7. Use the colour-destination command workflow demonstrated in the project, including destination selection and return/stop commands.

> Exact launch commands and package-specific setup should be added alongside the corresponding source files before treating this README as a reproducible installation guide.

## Demonstration

### Physical robot

![Physical TortoiseBot demonstration at 120 seconds](media/frame_120s.jpg)

The project video includes a physical demonstration segment. The still image above is extracted from that recording.

### ROS 2 / simulation workflow

![Simulation and ROS 2 workflow](media/frame_48s.jpg)

The recording also shows a Gazebo warehouse simulation and ROS 2 command/navigation workflow. These are presented as demonstration footage; they should not be confused with the physical robot hardware.

### Full video

[Open the project demonstration video](media/tortoisebot_demo.mp4)

## Repository contents

```text
.
├── README.md
├── media/
│   ├── tortoisebot_demo.mp4
│   ├── frame_24s.jpg
│   ├── frame_48s.jpg
│   ├── frame_84s.jpg
│   ├── frame_108s.jpg
│   └── frame_120s.jpg
└── docs/
    └── SOURCE_FILES_NOTE.md
```

## Source-code note

The separately supplied `tortoise bot.zip` was inspected. Its ROS 2 package is named `warehouse_bot` and describes a warehouse simulation using ROS 2 Jazzy and Gazebo Harmonic. It is not the TortoiseBot ROS 2 Galactic workspace described above. To avoid mixing two different codebases or misrepresenting the implementation, that archive is intentionally not copied into this repository. The correct TortoiseBot workspace/source files can be added when available.

## Acknowledgement

TortoiseBot is an open-source educational robot platform by [RigBetel Labs](https://github.com/rigbetellabs/tortoisebot). This repository documents an individual project implementation and demonstration; it is not the official upstream TortoiseBot repository.

---

<div align="center">Built while learning robotics, ROS 2, and autonomous systems.</div>
