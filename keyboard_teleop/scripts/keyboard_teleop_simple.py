#!/usr/bin/env python3

"""
Simple keyboard teleoperation demo that works without ROS2.
This version simulates the velocity commands and shows what would be published.
"""

import msvcrt
import time


class KeyboardTeleopSimple:
    """
    Simple keyboard teleoperation demo for testing without ROS2.
    
    This simulates the velocity commands that would be published to ROS2.
    Uses WASD keys for movement control:
    - W: Move forward
    - S: Move backward
    - A: Turn left
    - D: Turn right
    - Space: Stop
    - Q: Quit
    """
    
    def __init__(self):
        self.linear_speed = 0.5  # m/s
        self.angular_speed = 1.0  # rad/s
        
        # Current velocity
        self.current_velocity = {
            'linear_x': 0.0,
            'angular_z': 0.0
        }
        
        print('Keyboard Teleoperation Demo Started!')
        print('===================================')
        print('Controls:')
        print('  W - Move Forward')
        print('  S - Move Backward')
        print('  A - Turn Left')
        print('  D - Turn Right')
        print('  Space - Stop')
        print('  Q - Quit')
        print('===================================')
        print('Press any key to start...')
        
    def get_key(self):
        """Get a single keypress from the keyboard (Windows compatible)."""
        if msvcrt.kbhit():
            key = msvcrt.getch()
            if key == b'\xe0':  # Special key
                key = msvcrt.getch()
            return key.decode('utf-8', errors='ignore').lower()
        return None
        
    def publish_velocity(self):
        """Simulate publishing velocity command."""
        print(f"Publishing cmd_vel: linear_x={self.current_velocity['linear_x']:.2f}, angular_z={self.current_velocity['angular_z']:.2f}")
        
    def process_key(self, key):
        """Process keyboard input and update velocity accordingly."""
        if key is None:
            return True
            
        # Initialize velocity message
        linear_x = 0.0
        angular_z = 0.0
        
        if key == 'w':
            linear_x = self.linear_speed
            print('Moving Forward')
        elif key == 's':
            linear_x = -self.linear_speed
            print('Moving Backward')
        elif key == 'a':
            angular_z = self.angular_speed
            print('Turning Left')
        elif key == 'd':
            angular_z = -self.angular_speed
            print('Turning Right')
        elif key == ' ' or key == ' ':  # Space bar
            linear_x = 0.0
            angular_z = 0.0
            print('Stopping')
        elif key == 'q':
            print('Quitting...')
            return False
        else:
            # Unknown key, don't change velocity
            print(f'Unknown key: {key}')
            return True
            
        # Update current velocity
        self.current_velocity['linear_x'] = linear_x
        self.current_velocity['angular_z'] = angular_z
        
        # Simulate publishing
        self.publish_velocity()
        
        return True
        
    def run(self):
        """Main loop for keyboard teleoperation demo."""
        try:
            while True:
                key = self.get_key()
                if not self.process_key(key):
                    break
                    
                time.sleep(0.01)  # Small delay to prevent high CPU usage
                
        except KeyboardInterrupt:
            print('\nInterrupted by user')
        finally:
            # Stop the robot before exiting
            print('Stopping robot...')
            print(f"Final cmd_vel: linear_x=0.00, angular_z=0.00")
            print('Demo completed!')


def main():
    """Main function to run the keyboard teleoperation demo."""
    try:
        demo = KeyboardTeleopSimple()
        demo.run()
    except Exception as e:
        print(f"Error: {e}")
        input("Press Enter to exit...")


if __name__ == '__main__':
    main()
