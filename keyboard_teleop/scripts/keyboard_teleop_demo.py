#!/usr/bin/env python3

"""
Demo version of keyboard teleoperation that works without ROS2.
This version simulates the velocity commands and shows what would be published.
"""

import msvcrt
import time
import json


class KeyboardTeleopDemo:
    """
    Demo version of keyboard teleoperation for testing without ROS2.
    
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
            'linear': {'x': 0.0, 'y': 0.0, 'z': 0.0},
            'angular': {'x': 0.0, 'y': 0.0, 'z': 0.0}
        }
        
        print('🎮 Keyboard Teleoperation Demo Started!')
        print('=====================================')
        print('Controls:')
        print('  W - Move Forward')
        print('  S - Move Backward')
        print('  A - Turn Left')
        print('  D - Turn Right')
        print('  Space - Stop')
        print('  Q - Quit')
        print('=====================================')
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
        print(f"📡 Publishing cmd_vel: {json.dumps(self.current_velocity, indent=2)}")
        
    def process_key(self, key):
        """Process keyboard input and update velocity accordingly."""
        if key is None:
            return True
            
        # Initialize velocity message
        velocity = {
            'linear': {'x': 0.0, 'y': 0.0, 'z': 0.0},
            'angular': {'x': 0.0, 'y': 0.0, 'z': 0.0}
        }
        
        if key == 'w':
            velocity['linear']['x'] = self.linear_speed
            print('🚀 Moving Forward')
        elif key == 's':
            velocity['linear']['x'] = -self.linear_speed
            print('🔙 Moving Backward')
        elif key == 'a':
            velocity['angular']['z'] = self.angular_speed
            print('↶ Turning Left')
        elif key == 'd':
            velocity['angular']['z'] = -self.angular_speed
            print('↷ Turning Right')
        elif key == ' ' or key == ' ':  # Space bar
            velocity['linear']['x'] = 0.0
            velocity['angular']['z'] = 0.0
            print('⏹️ Stopping')
        elif key == 'q':
            print('👋 Quitting...')
            return False
        else:
            # Unknown key, don't change velocity
            print(f'❓ Unknown key: {key}')
            return True
            
        # Update current velocity
        self.current_velocity = velocity
        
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
            print('\n⚠️ Interrupted by user')
        finally:
            # Stop the robot before exiting
            print('🛑 Stopping robot...')
            stop_velocity = {
                'linear': {'x': 0.0, 'y': 0.0, 'z': 0.0},
                'angular': {'x': 0.0, 'y': 0.0, 'z': 0.0}
            }
            print(f"📡 Final cmd_vel: {json.dumps(stop_velocity, indent=2)}")
            print('✅ Demo completed!')


def main():
    """Main function to run the keyboard teleoperation demo."""
    try:
        demo = KeyboardTeleopDemo()
        demo.run()
    except Exception as e:
        print(f"❌ Error: {e}")
        input("Press Enter to exit...")


if __name__ == '__main__':
    main()
