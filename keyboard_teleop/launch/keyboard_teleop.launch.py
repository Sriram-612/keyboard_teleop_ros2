#!/usr/bin/env python3

from launch import LaunchDescription
from launch_ros.actions import Node
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration


def generate_launch_description():
    """Generate launch description for keyboard teleoperation."""
    
    # Declare launch arguments
    cmd_vel_topic_arg = DeclareLaunchArgument(
        'cmd_vel_topic',
        default_value='cmd_vel',
        description='Topic name for velocity commands'
    )
    
    linear_speed_arg = DeclareLaunchArgument(
        'linear_speed',
        default_value='0.5',
        description='Linear speed for robot movement (m/s)'
    )
    
    angular_speed_arg = DeclareLaunchArgument(
        'angular_speed',
        default_value='1.0',
        description='Angular speed for robot rotation (rad/s)'
    )
    
    # Keyboard teleoperation node
    keyboard_teleop_node = Node(
        package='keyboard_teleop',
        executable='keyboard_teleop.py',
        name='keyboard_teleop',
        output='screen',
        parameters=[{
            'cmd_vel_topic': LaunchConfiguration('cmd_vel_topic'),
            'linear_speed': LaunchConfiguration('linear_speed'),
            'angular_speed': LaunchConfiguration('angular_speed'),
        }],
        remappings=[
            ('cmd_vel', LaunchConfiguration('cmd_vel_topic')),
        ]
    )
    
    return LaunchDescription([
        cmd_vel_topic_arg,
        linear_speed_arg,
        angular_speed_arg,
        keyboard_teleop_node,
    ])
