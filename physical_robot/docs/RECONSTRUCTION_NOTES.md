# Reconstruction notes

This source package was authored as a fresh reconstruction from prior project discussion. It is not the original code recovered from the Raspberry Pi.

## Project facts supplied in earlier discussion

- Physical platform: TortoiseBot.
- OS on Pi: Ubuntu 20.04.6 LTS, ARM64.
- ROS distribution: Galactic.
- Workspace mentioned: `~/ros2_ws`.
- LiDAR: YDLIDAR X2.
- Navigation goal: mapping with Cartographer, then Nav2 navigation with RViz2 initial pose and clicked goal.
- Colour navigation commands mentioned: `go to <colour>`, `back home`, `position`, `stop`, `quit`.
- Colour shorthand mentioned: `rd`, `grn`, `yell`, `bl`.
- Front LiDAR stop protection was part of the requested behaviour.
- Prior troubleshooting included `/scan` QoS mismatch and no-scan movement cancellation.
- Prior route distances mentioned: Home → Green approximately 200 cm; Green → Red → Blue → Yellow approximately 100 cm per leg.
- A 2 ft × 2 ft tile was mentioned.
- Turning calibration had previously been inaccurate.

## What this reconstructed package does not claim

- It does not claim to recreate exact historic motor PWM, encoder, odometry, TF, Cartographer, Nav2, or YDLIDAR driver configurations.
- The command node uses timed open-loop velocity commands. Timed travel is not a reliable substitute for odometry or Nav2.
- The route layout, orientation at each colour, and reverse path were not specified in enough detail to implement exact waypoint navigation.
- The YAML timing values are placeholders and must be calibrated.

## Recommended next integration

Bring in the real robot's existing bringup, firmware, YDLIDAR, Cartographer, and Nav2 packages/configurations from the actual workspace if they are available. Then replace timed movement with Nav2 NavigateToPose goals or closed-loop odometry-based control.
