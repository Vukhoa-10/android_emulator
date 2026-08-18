# Troubleshooting Guide (Hướng dẫn khắc phục sự cố)

## Common Issues and Solutions

### 1. QEMU Not Found

**Error:**
```
'qemu-system-x86_64' is not recognized as an internal or external command
```

**Solutions:**

1. **Install QEMU:**
   - Download: https://www.qemu.org/download/#windows
   - Run installer
   - **Check:** "Add QEMU to PATH"
   - Restart Command Prompt

2. **Verify installation:**
   ```bash
   qemu-system-x86_64 --version
   ```

3. **Add manually to PATH:**
   - Press Win + R, type: `sysdm.cpl`
   - Click "Environment Variables"
   - Add: `C:\Program Files\QEMU`
   - Restart Command Prompt

---

### 2. ADB Not Found

**Error:**
```
'adb' is not recognized
```

**Solutions:**

1. **Download ADB:**
   - https://developer.android.com/studio/releases/platform-tools
   - Extract to: `C:\Android\platform-tools`

2. **Add to PATH:**
   ```bash
   setx PATH "%PATH%;C:\Android\platform-tools"
   ```

3. **Verify:**
   ```bash
   adb version
   ```

---

### 3. Android Images Not Found

**Error:**
```
ERROR: Android system image not found!
Please download from: https://developer.android.com/about/versions/13/download
```

**Solutions:**

1. **Download Android image:**
   - https://developer.android.com/about/versions/13/download
   - Choose: x86_64 architecture
   - Download SDK Platform

2. **Extract files:**
   ```
   images/
   ├── system.img
   ├── kernel-qemu2
   ├── ramdisk.img
   ```

3. **Verify folder structure:**
   ```bash
   dir images
   # Should show system.img, kernel-qemu2, ramdisk.img
   ```

---

### 4. Emulator Starts But Android Won't Boot

**Symptoms:**
- QEMU window opens
- Black screen or QEMU logo only
- No Android logo after 1-2 minutes

**Solutions:**

1. **Wait longer:**
   - First boot takes 3-5 minutes
   - Wait before closing

2. **Check kernel image:**
   ```bash
   dir images\kernel-qemu2
   # File should exist and be >5MB
   ```

3. **Verify Android image:**
   ```bash
   dir images\system.img
   # File should be 1-2 GB
   ```

4. **Try different resolution:**
   - Edit config.yaml
   - Change resolution to 1024x768
   - Restart emulator

5. **Check CPU/RAM:**
   - Minimum: 2 cores, 2GB RAM
   - Recommended: 4 cores, 4GB RAM

---

### 5. ADB Connection Failed

**Error:**
```
error: could not connect to TCP port 5555
```

**Solutions:**

1. **Wait for Android to boot:**
   ```bash
   # Wait 30 seconds from emulator start
   # Then run:
   adb connect localhost:5555
   ```

2. **Kill ADB server:**
   ```bash
   adb kill-server
   adb devices
   ```

3. **Check port availability:**
   ```bash
   netstat -an | findstr 5555
   # Should show LISTENING on 5555
   ```

4. **Change port in config.yaml:**
   ```yaml
   emulator:
     port: 5556  # Try different port
   ```

5. **Verify emulator started:**
   - Look for QEMU window
   - Check console output
   - No error messages

---

### 6. Low FPS / Slow Performance

**Symptoms:**
- Game runs at <30 FPS
- Stuttering or lag
- Slow app launch

**Solutions:**

1. **Increase CPU cores:**
   ```yaml
   emulator:
     cpu_cores: 6  # Increase from 4
   ```

2. **Increase RAM:**
   ```yaml
   emulator:
     ram_mb: 6144  # Increase from 4096
   ```

3. **Close background apps:**
   - Chrome, Discord, etc.
   - Focus on emulator only

4. **Reduce resolution:**
   ```yaml
   emulator:
     resolution: 1024x768  # Lower from 1280x720
   ```

5. **Update GPU drivers:**
   - NVIDIA/AMD/Intel website
   - Download latest driver
   - Restart computer

6. **Disable VSync:**
   ```yaml
   emulator:
     enable_vsync: false
   ```

---

### 7. Input Lag / Keyboard Not Responding

**Symptoms:**
- Keys delayed
- Game doesn't respond to input
- Mouse movement laggy

**Solutions:**

1. **Check emulator focus:**
   - Click on emulator window
   - Make sure it's focused

2. **Increase CPU cores:**
   - More cores = faster input processing
   - Set to 6-8 cores

3. **Disable VSync:**
   - Reduces input latency
   - Edit config.yaml

4. **Update keyboard driver:**
   - Device Manager
   - Update driver
   - Restart

5. **Check keybinding:**
   ```yaml
   keymapping:
     move_forward: w  # Correct?
   ```

---

### 8. Game Crashes Immediately

**Symptoms:**
- App launches then closes
- Crash dialog appears
- Error message

**Solutions:**

1. **Check logs:**
   ```bash
   adb logcat > crash.log
   # Run game and observe crash
   # Check crash.log for errors
   ```

2. **Reinstall game:**
   ```bash
   adb uninstall com.game.package
   adb install game.apk
   ```

3. **Check system resources:**
   ```bash
   adb shell free
   adb shell "cat /proc/cpuinfo | grep processor"
   ```

4. **Increase RAM:**
   ```yaml
   emulator:
     ram_mb: 6144  # 6GB
   ```

5. **Try different Android version:**
   - Android 12 usually most compatible
   - Try Android 13 if available

---

### 9. Disk Space Issues

**Error:**
```
ERROR: Not enough disk space
```

**Solutions:**

1. **Check free space:**
   ```bash
   dir C:
   # Look for free space
   ```

2. **Required space:**
   - System image: 1-2 GB
   - Userdata: 8 GB
   - SD card: 1 GB
   - Total: 10+ GB free needed

3. **Clean up:**
   - Delete temp files
   - Empty Recycle Bin
   - Uninstall unused apps

4. **Reduce image size:**
   ```yaml
   emulator:
     storage_gb: 8  # Reduce from 16
   ```

---

### 10. File Permissions Error

**Error:**
```
ERROR: Permission denied
```

**Solutions:**

1. **Run as Administrator:**
   - Right-click Command Prompt
   - "Run as Administrator"

2. **Fix folder permissions:**
   - Right-click `android_emulator` folder
   - Properties → Security
   - Edit → Give full permissions

3. **Check file ownership:**
   ```bash
   icacls images /grant %username%:F
   ```

---

## Getting Help

If issue persists:

1. **Collect information:**
   - Windows version: `systeminfo`
   - Error messages: Copy full text
   - Logs: `adb logcat > debug.log`

2. **Check documentation:**
   - [SETUP.md](SETUP.md) - Installation guide
   - [TUTORIAL.md](TUTORIAL.md) - Usage guide

3. **Search GitHub Issues:**
   - https://github.com/Vukhoa-10/android_emulator/issues

4. **Create issue:**
   - Describe problem clearly
   - Include error messages
   - Attach logs if needed

---

## Performance Benchmarks

**Expected performance:**

| CPU | RAM | Resolution | Expected FPS |
|-----|-----|------------|---------------|
| 2 cores | 2GB | 720p | 20-30 |
| 4 cores | 4GB | 720p | 40-60 |
| 6 cores | 6GB | 1080p | 50-80 |
| 8 cores | 8GB | 1080p | 60-120 |

If your FPS is lower than expected:
1. Check CPU/GPU usage
2. Close background apps
3. Update drivers
4. Increase allocation

---

Good luck! 🎮
