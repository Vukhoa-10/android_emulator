# Tutorial (Hướng dẫn sử dụng)

## Starting the Emulator

### Using Batch File

```bash
run_emulator.bat
```

This will:
1. Check QEMU installation
2. Create images if needed
3. Launch Android emulator
4. Wait for boot
5. Connect via ADB

### Using Python Script

```bash
python run_emulator.py
```

---

## Installing Games

### Method 1: ADB Command

```bash
# Install APK
adb install game.apk

# Install with reinstall
adb install -r game.apk

# Install on SD card
adb install -s game.apk
```

### Method 2: Google Play Store

1. On emulator, open **Google Play Store**
2. Sign in with Google account
3. Search for game
4. Click **Install**
5. Launch from home screen

---

## Running Games

### From Home Screen

1. Look for game icon
2. Double-click (or click in emulator)
3. Game launches

### From ADB

```bash
# Get package name
adb shell pm list packages | findstr game

# Launch app
adb shell am start -n com.game.package/com.game.MainActivity
```

---

## Keyboard Controls

### Default Mapping

| Key | Action |
|-----|--------|
| W | Move Forward |
| A | Move Left |
| S | Move Backward |
| D | Move Right |
| Space | Jump |
| E | Interact |
| Mouse Left Click | Tap/Attack |
| Mouse Right Click | Right-click/Aim |
| F1 | Toggle Mouse |
| ESC | Back/Exit |

### Mouse Control

- **Normal mode:** Mouse shows cursor, acts like touch
- **Capture mode:** Mouse locked to emulator, for camera control
- **Toggle:** Press F1

---

## Performance Optimization

### Check FPS (Performance Metrics)

```bash
# View system info
adb shell getprop

# Monitor performance
adb shell dumpsys meminfo

# View CPU info
adb shell cat /proc/cpuinfo
```

### Optimize Settings

Edit `config.yaml`:

```yaml
emulator:
  cpu_cores: 6        # Increase CPU
  ram_mb: 6144        # Increase RAM to 6GB
  fps_limit: 60       # Set FPS limit
```

### For Better Performance:

- Allocate more CPU cores (4-8)
- Increase RAM (4-8 GB)
- Close background apps
- Update GPU drivers
- Reduce screen resolution
- Disable VSync

---

## Managing Apps

### View Installed Apps

```bash
adb shell pm list packages
```

### Uninstall App

```bash
adb uninstall com.game.package
```

### Get App Info

```bash
adb shell dumpsys package com.game.package
```

### View Storage

```bash
adb shell du -sh /data
adb shell du -sh /sdcard
```

---

## File Management

### Push File to Emulator

```bash
adb push local_file.txt /sdcard/
```

### Pull File from Emulator

```bash
adb pull /sdcard/screenshot.png .
```

### List Files

```bash
adb shell ls /sdcard/
```

---

## Screen Recording

### Record Screen

```bash
# Record 60 seconds
adb shell screenrecord /sdcard/video.mp4 --time-limit 60

# Pull video to PC
adb pull /sdcard/video.mp4 .
```

---

## Logs and Debugging

### View System Logs

```bash
adb logcat

# Filter by app
adb logcat | findstr game_name

# Save to file
adb logcat > logs.txt
```

### Get Crash Logs

```bash
adb logcat > crash_log.txt
# Run game and reproduce crash
# Check crash_log.txt
```

---

## Settings

### Configure Display

```bash
# Change resolution
adb shell wm size 1280x720

# Change DPI
adb shell wm density 160

# Reset to default
adb shell wm size reset
adb shell wm density reset
```

### Network Settings

```bash
# Check network
adb shell getprop net.change

# Ping test
adb shell ping 8.8.8.8
```

---

## Tips & Tricks

### Create Backup

```bash
# Backup all data
adb backup -all -f backup.ab

# Restore backup
adb restore backup.ab
```

### Fast Boot (Snapshots)

```bash
# Create snapshot (if supported)
# Allows faster boot on restart
```

### Game Profiles

Edit `config.yaml` to create profiles:

```yaml
profiles:
  game1:
    fps_limit: 60
    cpu_cores: 6
    ram_mb: 6144
  
  game2:
    fps_limit: 30
    cpu_cores: 4
    ram_mb: 4096
```

---

## Common Issues

### Game Crashes

1. Check logs: `adb logcat > crash.log`
2. Try reinstalling: `adb uninstall com.game.package && adb install game.apk`
3. Check system resources: `adb shell free`
4. Update GPU drivers

### Low FPS

1. Increase RAM and CPU cores
2. Reduce resolution
3. Close background apps
4. Update drivers

### Input Lag

1. Disable VSync in config
2. Increase CPU cores
3. Close background apps
4. Update keyboard/mouse drivers

---

## Next Steps

1. Try different games
2. Create game-specific profiles
3. Experiment with settings
4. Share feedback!

Enjoy gaming! 🎮
