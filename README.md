# Turret

Real-time Python/OpenCV object tracker wired to a CMake-compiled C++ shared library (`.so`) via `ctypes` to compute pan/tilt kinematics.

## Embodied AI Architecture Series
| Stage | Project | Architecture Boundary | Status |
|---|---|---|---|
| 1 | **Turret** (This Repo) | Single-process C++ `.so` + Python `ctypes` | In Progress |
| 2 | **Puppeteer** | Two-process TCP sockets + JSON + OOP Kinematics | Planned |
| 3 | **Sentinel** | ROS 2 Humble (`rclpy` / `rclcpp`) + Gazebo | Planned |
