#!/usr/bin/env python3

import sys
import select
import termios
import tty
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from std_msgs.msg import String


class KeyboardTeleopNode(Node):
    """
    ROS2 Node for keyboard-based robot teleoperation.
    
    This node reads keyboard input and publishes velocity commands to the cmd_vel topic.
    Uses WASD keys for movement control:
    - W: Move forward
    - S: Move backward
    - A: Turn left
    - D: Turn right
    - Space: Stop
    - Q: Quit
    """
    
    def __init__(self):
        super().__init__('keyboard_teleop')
        
        # Create publisher for velocity commands
        self.cmd_vel_pub = self.create_publisher(Twist, 'cmd_vel', 10)
        
        # Create publisher for status messages
        self.status_pub = self.create_publisher(String, 'teleop_status', 10)
        
        # Velocity parameters
        self.linear_speed = 0.5  # m/s
        self.angular_speed = 1.0  # rad/s
        
        # Create timer for publishing commands
        self.timer = self.create_timer(0.1, self.publish_velocity)
        
        # Initialize current velocity
        self.current_velocity = Twist()
        
        # Setup terminal for non-blocking input
        self.setup_terminal()
        
        self.get_logger().info('Keyboard Teleoperation Node started!')
        self.get_logger().info('Controls: W=Forward, S=Backward, A=Left, D=Right, Space=Stop, Q=Quit')
        
    def setup_terminal(self):
        """Setup terminal for non-blocking keyboard input."""
        self.old_settings = termios.tcgetattr(sys.stdin)
        tty.setraw(sys.stdin.fileno())
        
    def restore_terminal(self):
        """Restore terminal settings."""
        termios.tcsetattr(sys.stdin, termios.TCSADRAIN, self.old_settings)
        
    def get_key(self):
        """Get a single keypress from the keyboard."""
        if select.select([sys.stdin], [], [], 0.1)[0]:
            return sys.stdin.read(1)
        return None
        
    def publish_velocity(self):
        """Publish current velocity command."""
        self.cmd_vel_pub.publish(self.current_velocity)
        
    def process_key(self, key):
        """Process keyboard input and update velocity accordingly."""
        if key is None:
            return True
            
        key = key.lower()
        
        # Initialize velocity message
        twist = Twist()
        
        if key == 'w':
            twist.linear.x = self.linear_speed
            self.get_logger().info('Moving Forward')
        elif key == 's':
            twist.linear.x = -self.linear_speed
            self.get_logger().info('Moving Backward')
        elif key == 'a':
            twist.angular.z = self.angular_speed
            self.get_logger().info('Turning Left')
        elif key == 'd':
            twist.angular.z = -self.angular_speed
            self.get_logger().info('Turning Right')
        elif key == ' ':  # Space bar
            twist.linear.x = 0.0
            twist.angular.z = 0.0
            self.get_logger().info('Stopping')
        elif key == 'q':
            self.get_logger().info('Quitting...')
            return False
        else:
            # Unknown key, don't change velocity
            return True
            
        # Update current velocity
        self.current_velocity = twist
        
        # Publish status message
        status_msg = String()
        if twist.linear.x > 0:
            status_msg.data = "Moving Forward"
        elif twist.linear.x < 0:
            status_msg.data = "Moving Backward"
        elif twist.angular.z > 0:
            status_msg.data = "Turning Left"
        elif twist.angular.z < 0:
            status_msg.data = "Turning Right"
        else:
            status_msg.data = "Stopped"
            
        self.status_pub.publish(status_msg)
        
        return True
        
    def run(self):
        """Main loop for keyboard teleoperation."""
        try:
            while rclpy.ok():
                key = self.get_key()
                if not self.process_key(key):
                    break
                    
                rclpy.spin_once(self, timeout_sec=0.01)
                
        except KeyboardInterrupt:
            self.get_logger().info('Interrupted by user')
        finally:
            # Stop the robot before exiting
            self.get_logger().info('Stopping robot...')
            stop_twist = Twist()
            self.cmd_vel_pub.publish(stop_twist)
            self.restore_terminal()


def main(args=None):
    """Main function to run the keyboard teleoperation node."""
    rclpy.init(args=args)
    
    try:
        node = KeyboardTeleopNode()
        node.run()
    except Exception as e:
        print(f"Error: {e}")
    finally:
        rclpy.shutdown()


if __name__ == '__main__':
    main()
