@echo off
REM Android Gaming Emulator - Batch Launcher
REM Giả lập Android - Chương trình khởi chạy
REM This script launches the Android emulator using QEMU

echo ========================================
echo Android Gaming Emulator 2024
echo ========================================
echo.

REM Check if QEMU is installed
where qemu-system-x86_64 >nul 2>nul
if %errorlevel% neq 0 (
    echo ERROR: QEMU not found!
    echo Please install QEMU from: https://www.qemu.org/download/#windows
    pause
    exit /b 1
)

echo [*] QEMU found - OK!
echo.

REM Create images directory if not exists
if not exist "images" (
    echo [*] Creating images directory...
    mkdir images
)

REM Check if Android images exist
if not exist "images\system.img" (
    echo.
    echo WARNING: Android system image not found!
    echo Please download Android image from:
    echo https://developer.android.com/about/versions/13/download
    echo.
    echo Extract system.img to: images\system.img
    echo.
    pause
)

REM Configuration variables
set CPU_CORES=4
set RAM=4096M
set RESOLUTION=1280x720
set PORT=5555
set KERNEL=images\kernel-qemu2
set INITRD=images\ramdisk.img
set SYSTEM=images\system.img
set USERDATA=images\userdata.img
set SDCARD=images\sdcard.img

echo [*] Starting Android Emulator...
echo     CPU Cores: %CPU_CORES%
echo     RAM: %RAM%
echo     Resolution: %RESOLUTION%
echo     ADB Port: %PORT%
echo.

REM Create userdata and sdcard images if they don't exist
if not exist "%USERDATA%" (
    echo [*] Creating userdata image...
    qemu-img create -f qcow2 "%USERDATA%" 8G
)

if not exist "%SDCARD%" (
    echo [*] Creating SD card image...
    qemu-img create -f qcow2 "%SDCARD%" 1G
)

echo.
echo [*] Launching QEMU...
echo.

REM Launch QEMU with Android
qemu-system-x86_64 ^
  -m %RAM% ^
  -smp cores=%CPU_CORES% ^
  -kernel %KERNEL% ^
  -initrd %INITRD% ^
  -drive file=%SYSTEM%,format=raw,index=0 ^
  -drive file=%USERDATA%,format=qcow2,index=1 ^
  -drive file=%SDCARD%,format=qcow2,index=2 ^
  -netdev user,id=mynet,hostfwd=tcp::%PORT%-:5555 ^
  -device virtio-net-pci,netdev=mynet ^
  -device virtio-gpu-gl ^
  -display gtk,zoom-to-fit=on ^
  -serial stdio ^
  -show-cursor

echo.
echo [*] Emulator closed.
pause
