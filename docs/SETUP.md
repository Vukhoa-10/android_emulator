# Setup Guide (Hướng dẫn cài đặt)

## Prerequisites (Yêu cầu)

Trước khi bắt đầu, bạn cần cài đặt:

### 1. Git
- Download: https://git-scm.com/download/win
- Verify: `git --version`

### 2. QEMU
- Download: https://www.qemu.org/download/#windows
- Download file: `qemu-w64-setup-xxxxx.exe`
- Install with default settings
- **Important:** Check "Add QEMU to PATH" during installation
- Verify: `qemu-system-x86_64 --version`

### 3. ADB (Android Debug Bridge)
- Download: https://developer.android.com/studio/releases/platform-tools
- Download: `platform-tools-latest-windows.zip`
- Extract to: `C:\Android\platform-tools`
- Add to PATH:
  ```bash
  setx PATH "%PATH%;C:\Android\platform-tools"
  ```
- Verify: `adb version`

### 4. Python 3.8+
- Download: https://www.python.org/downloads/
- **Important:** Check "Add Python to PATH" during installation
- Verify: `python --version`

### 5. Android System Image
- Download from: https://developer.android.com/about/versions/13/download
- Choose: x86_64 architecture
- Extract files to: `images/` folder in project
  - `system.img`
  - `kernel-qemu2`
  - `ramdisk.img` (optional)

---

## Installation Steps (Các bước cài đặt)

### Step 1: Clone Repository

```bash
git clone https://github.com/Vukhoa-10/android_emulator.git
cd android_emulator
```

### Step 2: Install Python Dependencies

```bash
pip install -r requirements.txt
```

### Step 3: Download Android Images

1. Go to: https://developer.android.com/about/versions/13/download
2. Click "SDK Platform"
3. Download x86_64 image
4. Extract to `images/` folder

Your folder structure should look like:
```
images/
├── system.img          (1-2 GB)
├── kernel-qemu2        (5-10 MB)
├── ramdisk.img         (100-200 MB)
├── userdata.img        (auto-created)
└── sdcard.img          (auto-created)
```

### Step 4: Configure (Optional)

Edit `config.yaml` to customize:
```yaml
emulator:
  cpu_cores: 4           # Adjust to your CPU cores
  ram_mb: 4096          # Adjust to your available RAM
  resolution: 1280x720
  dpi: 160
```

---

## Running the Emulator

### Method 1: Batch File (Recommended for Windows)

```bash
run_emulator.bat
```

### Method 2: Python Script

```bash
python run_emulator.py
```

### Method 3: Manual QEMU Command

```bash
qemu-system-x86_64 -m 4096 -smp cores=4 -kernel images/kernel-qemu2 -initrd images/ramdisk.img -drive file=images/system.img,format=raw,index=0 -drive file=images/userdata.img,format=qcow2,index=1 -netdev user,id=mynet,hostfwd=tcp::5555-:5555 -device virtio-net-pci,netdev=mynet -device virtio-gpu-gl -display gtk,zoom-to-fit=on -serial stdio -show-cursor
```

---

## First Boot (Lần khởi động đầu tiên)

1. **Wait for Android to boot** (30-60 seconds on first boot)
2. **You should see:**
   - QEMU window appears
   - Android logo
   - Android system starts
   - Home screen appears

3. **Connect via ADB:**
   ```bash
   adb connect localhost:5555
   adb devices
   ```
   You should see: `emulator connected`

---

## Installing Games/Apps

### Via ADB Command

```bash
adb install path/to/game.apk
```

### Via Drag and Drop (if supported)

Drag APK file to emulator window.

### Via Google Play Store

1. Open Google Play Store on emulator
2. Sign in with Google account
3. Search and install app

---

## Troubleshooting

### "QEMU not found"
- Install QEMU from https://www.qemu.org/download/#windows
- Make sure "Add to PATH" is checked
- Restart Command Prompt

### "ADB not recognized"
- Extract platform-tools to `C:\Android\platform-tools`
- Add to PATH: `setx PATH "%PATH%;C:\Android\platform-tools"`
- Restart Command Prompt

### "Android image not found"
- Download from https://developer.android.com/about/versions/13/download
- Extract system.img to `images/system.img`

### Emulator runs slowly
- Increase RAM in config.yaml
- Close background applications
- Update GPU drivers
- Reduce resolution

### ADB connection fails
- Wait 10-15 seconds for Android to fully boot
- Check port 5555 is not in use: `netstat -an | findstr 5555`
- Try: `adb kill-server` then `adb connect localhost:5555`

---

## Next Steps

1. Read [TUTORIAL.md](TUTORIAL.md) for usage guide
2. Install some games and test
3. Check [TROUBLESHOOTING.md](TROUBLESHOOTING.md) for common issues
4. Customize config.yaml for your system

Enjoy! 🎮
