# Android Gaming Emulator 🎮

High-performance Android emulator for Windows using QEMU with Python wrapper.

**Giả lập Android hiệu suất cao cho Windows**

## Features (Tính năng)

✅ QEMU-based Android emulation (Giả lập Android bằng QEMU)
✅ Python control interface (Giao diện điều khiển bằng Python)
✅ FPS monitoring (Theo dõi FPS)
✅ APK installation support (Cài đặt APK)
✅ ADB integration (Tích hợp ADB)
✅ Keyboard mapping (Ánh xạ phím)
✅ Performance metrics (Metrics hiệu suất)

## Quick Start

### Prerequisites (Yêu cầu)

- Windows 10/11
- Git
- QEMU (qemu-system-x86_64)
- ADB (Android Debug Bridge)
- Python 3.8+

### Installation (Cài đặt)

```bash
# Clone repository
git clone https://github.com/Vukhoa-10/android_emulator.git
cd android_emulator

# Install dependencies
pip install -r requirements.txt

# Create Android images folder
mkdir -p images
```

### Running (Chạy)

```bash
# Start emulator
python run_emulator.py

# Or use batch file (Windows)
run_emulator.bat
```

## Project Structure

```
.
├── run_emulator.bat              # Batch script to launch
├── run_emulator.py               # Python launcher
├── requirements.txt              # Dependencies
├── config.yaml                   # Configuration
├── images/                       # Android images folder
│   ├── system.img               # Android system image
│   ├── userdata.img             # User data
│   └── sdcard.img               # SD card
└── docs/
    ├── SETUP.md                 # Setup guide
    ├── TUTORIAL.md              # Tutorial
    └── TROUBLESHOOTING.md       # Troubleshooting
```

## Configuration (Cấu hình)

Edit `config.yaml` to customize:

```yaml
emulator:
  cpu_cores: 4           # CPU cores
  ram_mb: 4096          # RAM in MB
  resolution: 1280x720  # Display resolution
  dpi: 160              # Screen DPI
  port: 5555            # ADB port
  fps_limit: 60         # FPS limit
```

## Keymapping (Ánh xạ phím)

Default keys:
- **W** - Move Forward
- **A** - Move Left
- **S** - Move Backward
- **D** - Move Right
- **Space** - Jump
- **E** - Interact
- **F1** - Toggle mouse capture
- **ESC** - Exit

## ADB Commands

```bash
# Check connection
adb devices

# Install APK
adb install game.apk

# Launch app
adb shell am start -n com.package/MainActivity

# View logs
adb logcat
```

## Performance Tips

💡 For best performance:
- Allocate 4-6 CPU cores
- Use 4-6 GB RAM
- Set resolution to 1280x720
- Disable background apps
- Update GPU drivers

## Troubleshooting (Khắc phục sự cố)

See [TROUBLESHOOTING.md](docs/TROUBLESHOOTING.md) for common issues.

## Documentation

- [Setup Guide (Hướng dẫn cài đặt)](docs/SETUP.md)
- [Tutorial (Hướng dẫn sử dụng)](docs/TUTORIAL.md)
- [Troubleshooting (Khắc phục sự cố)](docs/TROUBLESHOOTING.md)

## License

MIT License - Free to use and modify

## Support

Nếu gặp lỗi, tạo issue trên GitHub hoặc kiểm tra documentation.
