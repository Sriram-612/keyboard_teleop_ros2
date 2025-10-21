#!/usr/bin/env python3

"""
Simple test script for the keyboard teleoperation package.
This script tests the basic functionality without requiring ROS2 to be running.
"""

import sys
import os

# Add the package to the path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'keyboard_teleop'))

def test_import():
    """Test if the package can be imported."""
    try:
        import keyboard_teleop
        print("[OK] Package import successful")
        return True
    except ImportError as e:
        print(f"[ERROR] Package import failed: {e}")
        return False

def test_file_structure():
    """Test if all required files exist."""
    required_files = [
        'package.xml',
        'CMakeLists.txt',
        'setup.py',
        'README.md',
        'scripts/keyboard_teleop.py',
        'launch/keyboard_teleop.launch.py',
        'launch/simple_teleop.launch.py',
        'keyboard_teleop/__init__.py',
        'resource/keyboard_teleop'
    ]
    
    all_exist = True
    for file_path in required_files:
        full_path = os.path.join(os.path.dirname(__file__), file_path)
        if os.path.exists(full_path):
            print(f"[OK] {file_path}")
        else:
            print(f"[MISSING] {file_path}")
            all_exist = False
    
    return all_exist

def test_script_executable():
    """Test if the main script is executable."""
    script_path = os.path.join(os.path.dirname(__file__), 'scripts', 'keyboard_teleop.py')
    
    if not os.path.exists(script_path):
        print("[ERROR] Main script not found")
        return False
    
    # Check if file has executable permissions (Unix-like systems)
    if hasattr(os, 'access'):
        if os.access(script_path, os.X_OK):
            print("[OK] Script is executable")
            return True
        else:
            print("[WARNING] Script exists but may not be executable (try: chmod +x scripts/keyboard_teleop.py)")
            return True  # Not a critical error on Windows
    
    print("[OK] Script file exists")
    return True

def main():
    """Run all tests."""
    print("Testing Keyboard Teleoperation Package")
    print("=" * 40)
    
    tests = [
        ("File Structure", test_file_structure),
        ("Script Executable", test_script_executable),
        ("Package Import", test_import),
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        print(f"\n{test_name}:")
        if test_func():
            passed += 1
        else:
            print(f"  Test failed!")
    
    print(f"\n{'=' * 40}")
    print(f"Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("[SUCCESS] All tests passed! Package is ready to use.")
        print("\nNext steps:")
        print("1. Build the package: colcon build --packages-select keyboard_teleop")
        print("2. Source the workspace: source install/setup.bash")
        print("3. Run the teleoperation: ros2 run keyboard_teleop keyboard_teleop.py")
    else:
        print("[FAILED] Some tests failed. Please check the issues above.")
    
    return passed == total

if __name__ == '__main__':
    success = main()
    sys.exit(0 if success else 1)
