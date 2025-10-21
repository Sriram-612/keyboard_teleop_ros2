@echo off
echo ROS2 Humble Installation for Windows
echo ====================================
echo.

echo Checking prerequisites...

REM Check Python
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8+ from https://python.org
    pause
    exit /b 1
)
echo ✓ Python is installed

REM Check Git
git --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Git is not installed or not in PATH
    echo Please install Git from https://git-scm.com
    pause
    exit /b 1
)
echo ✓ Git is installed

echo.
echo Prerequisites check completed!
echo.
echo Please follow these steps manually:
echo.
echo 1. Download ROS2 Humble from:
echo    https://github.com/ros2/ros2/releases/download/release-humble-20241213/ros2-humble-20241213-windows-release-amd64.zip
echo.
echo 2. Extract it to C:\opt\ros\humble
echo.
echo 3. Install Visual Studio 2019/2022 with C++ build tools
echo.
echo 4. Run the PowerShell setup script:
echo    powershell -ExecutionPolicy Bypass -File setup_ros2_windows.ps1
echo.
echo 5. Or install Python packages manually:
echo    pip install colcon-common-extensions keyboard pygame
echo.
pause
