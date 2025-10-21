@echo off
echo Setting up ROS2 Humble environment...

REM Source ROS2 setup
if exist "C:\opt\ros\humble\local_setup.bat" (
    call "C:\opt\ros\humble\local_setup.bat"
) else (
    echo WARNING: ROS2 Humble not found at C:\opt\ros\humble
    echo Please download and extract ROS2 Humble to this location
    echo Download from: https://github.com/ros2/ros2/releases/download/release-humble-20241213/ros2-humble-20241213-windows-release-amd64.zip
    pause
    exit /b 1
)

REM Source workspace if it exists
if exist "install\setup.bat" (
    call "install\setup.bat"
)

REM Set environment variables
set ROS_DOMAIN_ID=0
set ROS_LOCALHOST_ONLY=0

echo ROS2 Humble environment is ready!
echo.
echo You can now:
echo 1. Build your workspace: colcon build --packages-select keyboard_teleop
echo 2. Source your workspace: call install\setup.bat
echo 3. Run your nodes: ros2 run keyboard_teleop keyboard_teleop.py
echo.
