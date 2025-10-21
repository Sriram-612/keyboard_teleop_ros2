# ROS2 Humble Installation Guide for Windows 10/11

This guide will help you install ROS2 Humble and all necessary dependencies for the keyboard teleoperation project.

## ✅ Prerequisites Already Installed

- ✅ **Python 3.13.3** - Already installed and working
- ✅ **Git 2.50.0** - Already installed and working
- ✅ **Python packages** - Successfully installed:
  - `colcon-common-extensions` (for building ROS2 packages)
  - `keyboard` (for keyboard input handling)
  - `pygame` (for enhanced input support)

## 🔧 Still Need to Install

### 1. Visual Studio 2019/2022 (REQUIRED)

**Download Link:** https://visualstudio.microsoft.com/vs/community/

**During Installation, Select:**
- ✅ **Desktop development with C++** workload
- ✅ **Windows 10/11 SDK**
- ✅ **CMake tools for C++**
- ✅ **MSVC v143 compiler toolset**

### 2. ROS2 Humble Binary

**Download Link:** https://github.com/ros2/ros2/releases/download/release-humble-20241213/ros2-humble-20241213-windows-release-amd64.zip

**Installation Steps:**
1. Download the zip file (approximately 1.2 GB)
2. Extract it to `C:\opt\ros\humble`
3. The final structure should be: `C:\opt\ros\humble\local_setup.bat`

## 🚀 Quick Installation

### Option 1: Automated Setup (Recommended)

Run the PowerShell setup script I created:

```powershell
# Run as Administrator
powershell -ExecutionPolicy Bypass -File setup_ros2_windows.ps1
```

### Option 2: Manual Installation

1. **Create directories:**
   ```cmd
   mkdir C:\opt\ros\humble
   ```

2. **Extract ROS2:**
   - Download the ROS2 zip file
   - Extract contents to `C:\opt\ros\humble`

3. **Test installation:**
   ```cmd
   C:\opt\ros\humble\local_setup.bat
   ros2 --help
   ```

## 🎯 Setting Up Your Workspace

After ROS2 is installed, set up your workspace:

```cmd
# Create workspace
mkdir C:\opt\ros2_ws
mkdir C:\opt\ros2_ws\src

# Copy your keyboard_teleop package
copy keyboard_teleop C:\opt\ros2_ws\src\

# Build the package
cd C:\opt\ros2_ws
C:\opt\ros\humble\local_setup.bat
colcon build --packages-select keyboard_teleop

# Source your workspace
call install\setup.bat

# Test the teleoperation
ros2 run keyboard_teleop keyboard_teleop.py
```

## 🎮 Testing Your Installation

### Test 1: ROS2 Basic Functionality
```cmd
C:\opt\ros\humble\local_setup.bat
ros2 node list
ros2 topic list
```

### Test 2: Your Keyboard Teleoperation
```cmd
cd C:\opt\ros2_ws
call install\setup.bat
ros2 run keyboard_teleop keyboard_teleop.py
```

### Test 3: Monitor Topics (in another terminal)
```cmd
cd C:\opt\ros2_ws
call install\setup.bat
ros2 topic echo /cmd_vel
```

## 🔧 Environment Setup Script

Create a batch file `setup_ros2.bat` in your workspace:

```batch
@echo off
echo Setting up ROS2 Humble environment...

REM Source ROS2 setup
call "C:\opt\ros\humble\local_setup.bat"

REM Source workspace
if exist "install\setup.bat" (
    call "install\setup.bat"
)

REM Set environment variables
set ROS_DOMAIN_ID=0
set ROS_LOCALHOST_ONLY=0

echo ROS2 environment is ready!
echo.
echo Available commands:
echo - ros2 run keyboard_teleop keyboard_teleop.py
echo - ros2 launch keyboard_teleop simple_teleop.launch.py
echo - ros2 topic echo /cmd_vel
echo.
```

## 🎯 Next Steps

1. **Install Visual Studio** (if not done yet)
2. **Download and extract ROS2 Humble** to `C:\opt\ros\humble`
3. **Run the setup script** or follow manual steps
4. **Test your installation** with the commands above
5. **Enjoy controlling robots with WASD keys!**

## 🆘 Troubleshooting

### Common Issues:

1. **"ros2 command not found"**
   - Make sure you've sourced ROS2: `C:\opt\ros\humble\local_setup.bat`

2. **Build errors**
   - Ensure Visual Studio is installed with C++ build tools
   - Check that you're in the correct workspace directory

3. **Permission errors**
   - Run PowerShell as Administrator for installation
   - Check file permissions in `C:\opt\ros\humble`

4. **Package not found**
   - Make sure you've sourced your workspace: `call install\setup.bat`

## 🎉 Success Indicators

You'll know everything is working when:
- ✅ `ros2 --help` shows the help message
- ✅ `ros2 node list` shows available nodes
- ✅ Your keyboard teleoperation node runs without errors
- ✅ You can see velocity commands when pressing WASD keys

---

**Ready to control robots with your keyboard!** 🚀🤖
