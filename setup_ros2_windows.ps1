# ROS2 Humble Installation Script for Windows
# This script helps set up ROS2 Humble and all dependencies

Write-Host "ROS2 Humble Installation Script for Windows" -ForegroundColor Green
Write-Host "===========================================" -ForegroundColor Green

# Check if running as administrator
$isAdmin = ([Security.Principal.WindowsPrincipal] [Security.Principal.WindowsIdentity]::GetCurrent()).IsInRole([Security.Principal.WindowsBuiltInRole] "Administrator")

if (-not $isAdmin) {
    Write-Host "WARNING: This script should be run as Administrator for full functionality" -ForegroundColor Yellow
}

# Create ROS2 directory
$ros2Dir = "C:\opt\ros\humble"
Write-Host "Creating ROS2 directory: $ros2Dir" -ForegroundColor Cyan

if (-not (Test-Path "C:\opt")) {
    New-Item -ItemType Directory -Path "C:\opt" -Force | Out-Null
}
if (-not (Test-Path "C:\opt\ros")) {
    New-Item -ItemType Directory -Path "C:\opt\ros" -Force | Out-Null
}

# Check if ROS2 zip file exists
$ros2Zip = "ros2-humble-windows-release-amd64.zip"
$ros2ZipPath = Join-Path $env:USERPROFILE "Downloads\$ros2Zip"

if (Test-Path $ros2ZipPath) {
    Write-Host "Found ROS2 zip file: $ros2ZipPath" -ForegroundColor Green
    
    # Extract ROS2
    Write-Host "Extracting ROS2 to $ros2Dir..." -ForegroundColor Cyan
    Expand-Archive -Path $ros2ZipPath -DestinationPath "C:\opt\ros\" -Force
    
    # Rename extracted folder
    $extractedFolder = "C:\opt\ros\ros2-humble-windows-release-amd64"
    if (Test-Path $extractedFolder) {
        if (Test-Path $ros2Dir) {
            Remove-Item $ros2Dir -Recurse -Force
        }
        Rename-Item $extractedFolder $ros2Dir
        Write-Host "ROS2 extracted successfully!" -ForegroundColor Green
    }
} else {
    Write-Host "ROS2 zip file not found. Please download it manually from:" -ForegroundColor Yellow
    Write-Host "https://github.com/ros2/ros2/releases/download/release-humble-20241213/ros2-humble-20241213-windows-release-amd64.zip" -ForegroundColor Yellow
    Write-Host "Save it to: $ros2ZipPath" -ForegroundColor Yellow
}

# Install Python packages for keyboard teleoperation
Write-Host "Installing Python packages for keyboard teleoperation..." -ForegroundColor Cyan

$pythonPackages = @(
    "colcon-common-extensions",
    "keyboard",
    "pygame"
)

foreach ($package in $pythonPackages) {
    Write-Host "Installing $package..." -ForegroundColor Cyan
    python -m pip install $package
}

# Create environment setup script
$setupScript = @"
@echo off
echo Setting up ROS2 Humble environment...

REM Source ROS2 setup
call "$ros2Dir\local_setup.bat"

REM Set environment variables
set ROS_DOMAIN_ID=0
set ROS_LOCALHOST_ONLY=0

echo ROS2 Humble environment is ready!
echo.
echo You can now:
echo 1. Build your workspace: colcon build
echo 2. Source your workspace: call install\setup.bat
echo 3. Run your nodes: ros2 run package_name node_name
echo.
"@

$setupScriptPath = "$ros2Dir\setup_ros2.bat"
$setupScript | Out-File -FilePath $setupScriptPath -Encoding ASCII
Write-Host "Created environment setup script: $setupScriptPath" -ForegroundColor Green

# Create workspace directory
$workspaceDir = "C:\opt\ros2_ws"
Write-Host "Creating ROS2 workspace: $workspaceDir" -ForegroundColor Cyan

if (-not (Test-Path $workspaceDir)) {
    New-Item -ItemType Directory -Path $workspaceDir -Force | Out-Null
    New-Item -ItemType Directory -Path "$workspaceDir\src" -Force | Out-Null
    Write-Host "Workspace created successfully!" -ForegroundColor Green
}

# Copy keyboard_teleop package to workspace
$currentDir = Get-Location
$teleopPackage = "keyboard_teleop"
$workspaceSrc = "$workspaceDir\src"

if (Test-Path "$currentDir\$teleopPackage") {
    $destPath = "$workspaceSrc\$teleopPackage"
    if (Test-Path $destPath) {
        Remove-Item $destPath -Recurse -Force
    }
    Copy-Item "$currentDir\$teleopPackage" $destPath -Recurse -Force
    Write-Host "Copied keyboard_teleop package to workspace!" -ForegroundColor Green
}

Write-Host "`nInstallation completed!" -ForegroundColor Green
Write-Host "===========================================" -ForegroundColor Green
Write-Host "Next steps:" -ForegroundColor Yellow
Write-Host "1. Run: $setupScriptPath" -ForegroundColor White
Write-Host "2. Navigate to workspace: cd $workspaceDir" -ForegroundColor White
Write-Host "3. Build the package: colcon build --packages-select keyboard_teleop" -ForegroundColor White
Write-Host "4. Source workspace: call install\setup.bat" -ForegroundColor White
Write-Host "5. Run teleoperation: ros2 run keyboard_teleop keyboard_teleop.py" -ForegroundColor White
Write-Host "`nEnjoy your ROS2 keyboard teleoperation!" -ForegroundColor Green
