# Keyboard Teleoperation for ROS2 Robots

This project implements a simple yet effective keyboard-based teleoperation system for controlling robots in ROS2 environments. Using Python (rclpy) and the standard ROS2 messaging system, the package allows a user to control a robot's linear and angular velocities in real-time using the keyboard keys W, A, S, D.

The project is designed to be fully compatible with both simulated robots (e.g., TurtleBot3 in Gazebo) and real robots subscribing to the cmd_vel topic. It demonstrates the core concepts of ROS2 programming including nodes, publishers, messages, and real-time control loops, providing a hands-on introduction to robot teleoperation and control.

## Key Features

- **Real-time keyboard control** for robot movement
- **Easy-to-use interface** with standard WASD keys
- **Publishes geometry_msgs/Twist messages** to the cmd_vel topic
- **Works in both simulation (Gazebo)** and real robot hardware
- **Graceful shutdown** with all velocities set to zero when quitting

## Technologies Used

- **ROS2 Humble/Foxy**
- **Python 3 (rclpy)**
- **geometry_msgs** for robot velocity commands
- **Terminal I/O** for keyboard input

## Installation

### Prerequisites

- ROS2 Humble or Foxy installed
- Python 3.8 or higher
- Linux/macOS (Windows support with WSL)

### Building the Package

1. Clone or download this package to your ROS2 workspace:

   ```bash
   cd ~/ros2_ws/src
   git clone <repository-url> keyboard_teleop
   # or copy the package files to this directory
   ```

2. Build the package:

   ```bash
   cd ~/ros2_ws
   colcon build --packages-select keyboard_teleop
   ```

3. Source the workspace:
   ```bash
   source install/setup.bash
   ```

## Usage

### Basic Usage

Run the keyboard teleoperation node:

```bash
ros2 run keyboard_teleop keyboard_teleop.py
```

### Using Launch Files

#### Simple Launch

```bash
ros2 launch keyboard_teleop simple_teleop.launch.py
```

#### Advanced Launch with Parameters

```bash
ros2 launch keyboard_teleop keyboard_teleop.launch.py \
    cmd_vel_topic:=/robot/cmd_vel \
    linear_speed:=0.3 \
    angular_speed:=0.8
```

### Keyboard Controls

| Key       | Action        |
| --------- | ------------- |
| **W**     | Move Forward  |
| **S**     | Move Backward |
| **A**     | Turn Left     |
| **D**     | Turn Right    |
| **Space** | Stop          |
| **Q**     | Quit          |

## Integration with Robots

### TurtleBot3 in Gazebo

1. Start Gazebo simulation:

   ```bash
   export TURTLEBOT3_MODEL=burger
   ros2 launch turtlebot3_gazebo empty_world.launch.py
   ```

2. In another terminal, run the teleoperation:
   ```bash
   ros2 run keyboard_teleop keyboard_teleop.py
   ```

### Custom Robot

Make sure your robot subscribes to the `cmd_vel` topic with `geometry_msgs/Twist` messages. The node will automatically publish velocity commands that your robot can consume.

## Topics

### Published Topics

- **`cmd_vel`** (`geometry_msgs/Twist`): Velocity commands for robot movement
- **`teleop_status`** (`std_msgs/String`): Status messages indicating current action

### Parameters

- **`linear_speed`** (double, default: 0.5): Maximum linear velocity in m/s
- **`angular_speed`** (double, default: 1.0): Maximum angular velocity in rad/s
- **`cmd_vel_topic`** (string, default: "cmd_vel"): Topic name for velocity commands

## Code Structure

```
keyboard_teleop/
├── CMakeLists.txt
├── package.xml
├── setup.py
├── README.md
├── launch/
│   ├── keyboard_teleop.launch.py
│   └── simple_teleop.launch.py
├── scripts/
│   └── keyboard_teleop.py
├── keyboard_teleop/
│   └── __init__.py
└── resource/
    └── keyboard_teleop
```

## Implementation Details

The main teleoperation node (`keyboard_teleop.py`) implements:

- **Non-blocking keyboard input** using terminal control
- **Real-time velocity publishing** at 10Hz
- **Graceful shutdown** ensuring robot stops when exiting
- **Status reporting** via ROS2 logging and topic publishing
- **Configurable speeds** via ROS2 parameters

## Troubleshooting

### Common Issues

1. **Permission denied when running script**:

   ```bash
   chmod +x scripts/keyboard_teleop.py
   ```

2. **Terminal input issues**: Make sure you're running from a proper terminal, not an IDE

3. **Robot not moving**: Check if the robot is subscribing to the correct `cmd_vel` topic

4. **Package not found**: Ensure you've sourced the workspace:
   ```bash
   source ~/ros2_ws/install/setup.bash
   ```

### Testing Without Robot

You can test the node by monitoring the published topics:

```bash
# Terminal 1: Run teleoperation
ros2 run keyboard_teleop keyboard_teleop.py

# Terminal 2: Monitor cmd_vel topic
ros2 topic echo /cmd_vel
```

## Contributing

Feel free to contribute to this project by:

- Adding new features (e.g., different control schemes)
- Improving the user interface
- Adding support for more robot platforms
- Enhancing documentation

## License

This project is licensed under the MIT License.

## Author

Your Name - your_email@example.com

## Acknowledgments

- ROS2 community for excellent documentation and examples
- TurtleBot3 team for providing great simulation environments
