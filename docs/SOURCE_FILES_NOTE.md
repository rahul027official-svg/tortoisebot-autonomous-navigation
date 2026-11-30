# Source files and repository scope

The uploaded archive named `tortoise bot.zip` contains a ROS 2 package called `warehouse_bot`.

Evidence from the package metadata:
- Package name: `warehouse_bot`
- Package description: warehouse robot navigation using pure Nav2
- Setup description: ROS 2 Jazzy and Gazebo Harmonic
- Contents: warehouse world, warehouse map, robot URDF, Nav2 configurations, multi-robot launch files, and Python navigation/metrics nodes.

This differs from the physical TortoiseBot setup described for this project (ROS 2 Galactic on Raspberry Pi with YDLIDAR X2, Cartographer SLAM, and Nav2). The archive is therefore not placed into this TortoiseBot repository. Keep it as a separate warehouse simulation project unless its relationship to the TortoiseBot implementation is confirmed.
