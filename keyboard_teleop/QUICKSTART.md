# Quick Start Guide - Keyboard Teleoperation

This guide will help you get started with the keyboard teleoperation package quickly.

## Prerequisites

- ROS2 Humble or Foxy installed
- Python 3.8+
- A robot or simulation environment that subscribes to `cmd_vel`

## Installation

1. **Navigate to your ROS2 workspace:**

   ```bash
   cd ~/ros2_ws/src
   ```

2. **Copy this package to your workspace:**

   ```bash
   cp -r /path/to/keyboard_teleop ./
   ```

3. **Build the package:**
   ```bash
   cd ~/ros2_ws
   colcon build --packages-select keyboard_teleop
   source install/setup.bash
   ```

## Usage

### Option 1: Direct Script Execution

```bash
ros2 run keyboard_teleop keyboard_teleop.py
```

### Option 2: Using Launch Files

```bash
# Simple launch
ros2 launch keyboard_teleop simple_teleop.launch.py

# Advanced launch with parameters
ros2 launch keyboard_teleop keyboard_teleop.launch.py \
    linear_speed:=0.3 \
    angular_speed:=0.8
```

## Controls

| Key       | Action        |
| --------- | ------------- |
| **W**     | Move Forward  |
| **S**     | Move Backward |
| **A**     | Turn Left     |
| **D**     | Turn Right    |
| **Space** | Stop          |
| **Q**     | Quit          |

## Testing Without Robot

1. **Run the teleoperation node:**

   ```bash
   ros2 run keyboard_teleop keyboard_teleop.py
   ```

2. **In another terminal, monitor the commands:**

   ```bash
   ros2 topic echo /cmd_vel
   ```

3. **Press keys and watch the velocity commands change!**

## With TurtleBot3 Simulation

1. **Start Gazebo:**

   ```bash
   export TURTLEBOT3_MODEL=burger
   ros2 launch turtlebot3_gazebo empty_world.launch.py
   ```

2. **Run teleoperation:**

   ```bash
   ros2 run keyboard_teleop keyboard_teleop.py
   ```

3. **Control the robot with WASD keys!**

## Troubleshooting

- **Package not found**: Make sure you've sourced the workspace
- **Script permission error**: Run `chmod +x scripts/keyboard_teleop.py`
- **Robot not moving**: Check if robot subscribes to `/cmd_vel` topic

## Need Help?

Check the full README.md for detailed documentation and examples.
