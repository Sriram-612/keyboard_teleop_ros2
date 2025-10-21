#!/usr/bin/env python3

from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    """Generate simple launch description for keyboard teleoperation."""
    
    # Simple keyboard teleoperation node
    keyboard_teleop_node = Node(
        package='keyboard_teleop',
        executable='keyboard_teleop.py',
        name='keyboard_teleop',
        output='screen'
    )
    
    return LaunchDescription([
        keyboard_teleop_node,
    ])
