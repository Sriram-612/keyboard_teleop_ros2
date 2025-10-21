#!/usr/bin/env python3

"""
Demo script for the Keyboard Teleoperation package.
This script shows how to use the teleoperation node programmatically.
"""

import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
import time

class TeleopDemo(Node):
    """Demo class showing how to use the teleoperation system."""
    
    def __init__(self):
        super().__init__('teleop_demo')
        
        # Create publisher for velocity commands
        self.cmd_vel_pub = self.create_publisher(Twist, 'cmd_vel', 10)
        
        self.get_logger().info('Teleoperation Demo started!')
        self.get_logger().info('This demo will send velocity commands automatically.')
        
    def demo_movements(self):
        """Demonstrate different robot movements."""
        movements = [
            ("Moving Forward", 0.5, 0.0),
            ("Moving Backward", -0.5, 0.0),
            ("Turning Left", 0.0, 1.0),
            ("Turning Right", 0.0, -1.0),
            ("Stopping", 0.0, 0.0),
        ]
        
        for description, linear_x, angular_z in movements:
            self.get_logger().info(f'Demo: {description}')
            
            # Create and publish velocity command
            twist = Twist()
            twist.linear.x = linear_x
            twist.angular.z = angular_z
            self.cmd_vel_pub.publish(twist)
            
            # Wait for 2 seconds
            time.sleep(2)
            
            # Stop the robot
            stop_twist = Twist()
            self.cmd_vel_pub.publish(stop_twist)
            time.sleep(1)
        
        self.get_logger().info('Demo completed!')
        
    def run_demo(self):
        """Run the complete demo."""
        try:
            # Wait a bit for the publisher to be ready
            time.sleep(1)
            
            # Run the demo movements
            self.demo_movements()
            
        except KeyboardInterrupt:
            self.get_logger().info('Demo interrupted by user')
        finally:
            # Ensure robot stops
            stop_twist = Twist()
            self.cmd_vel_pub.publish(stop_twist)
            self.get_logger().info('Robot stopped.')

def main(args=None):
    """Main function for the demo."""
    rclpy.init(args=args)
    
    try:
        demo = TeleopDemo()
        demo.run_demo()
    except Exception as e:
        print(f"Demo error: {e}")
    finally:
        rclpy.shutdown()

if __name__ == '__main__':
    main()
