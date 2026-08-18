#!/usr/bin/env python3
"""
Android Gaming Emulator - Python Launcher
Giả lập Android - Chương trình khởi chạy Python

This script manages the QEMU emulator and provides control interface.
Includes auto-download of Android 13 system images.
"""

import os
import sys
import subprocess
import time
import yaml
import requests
import zipfile
from pathlib import Path
from loguru import logger

# Configure logging
logger.remove()
logger.add(sys.stderr, format="<level>{level: <8}</level> | <cyan>{name}</cyan>:<cyan>{function}</cyan> - <level>{message}</level>")
logger.add("logs/emulator.log", format="{time} | {level: <8} | {name}:{function} - {message}")

class AndroidEmulator:
    """Main emulator control class"""
    
    def __init__(self, config_file="config.yaml"):
        """Initialize emulator"""
        self.config_file = config_file
        self.config = self.load_config()
        self.process = None
        self.images_dir = Path("images")
        
        logger.info("🎮 Android Gaming Emulator initialized")
    
    def load_config(self):
        """Load configuration from YAML file"""
        try:
            with open(self.config_file, 'r') as f:
                config = yaml.safe_load(f)
                logger.info(f"✅ Configuration loaded from {self.config_file}")
                return config
        except FileNotFoundError:
            logger.error(f"❌ Config file not found: {self.config_file}")
            return None
    
    def download_file(self, url, filepath, chunk_size=8192):
        """Download file with progress bar"""
        logger.info(f"📥 Downloading from {url}...")
        
        try:
            response = requests.get(url, stream=True)
            response.raise_for_status()
            
            total_size = int(response.headers.get('content-length', 0))
            downloaded = 0
            
            with open(filepath, 'wb') as f:
                for chunk in response.iter_content(chunk_size=chunk_size):
                    if chunk:
                        f.write(chunk)
                        downloaded += len(chunk)
                        if total_size:
                            percent = (downloaded / total_size) * 100
                            logger.info(f"⏳ Progress: {percent:.1f}% ({downloaded/1024/1024:.1f}MB / {total_size/1024/1024:.1f}MB)")
            
            logger.info(f"✅ Downloaded successfully to {filepath}")
            return True
        except Exception as e:
            logger.error(f"❌ Download failed: {e}")
            return False
    
    def download_android_images(self):
        """Auto-download Android 13 system images"""
        logger.info("🔍 Checking for Android system images...")
        
        if not self.images_dir.exists():
            self.images_dir.mkdir(exist_ok=True)
        
        # Check required files
        required_files = ['system.img', 'kernel-qemu2', 'ramdisk.img']
        missing_files = [f for f in required_files if not (self.images_dir / f).exists()]
        
        if not missing_files:
            logger.info("✅ All system images found!")
            return True
        
        logger.info(f"⚠️  Missing files: {', '.join(missing_files)}")
        logger.info("📥 Starting auto-download of Android 13 system images...")
        
        # Download URLs for Android 13 x86_64
        download_url = "https://dl.google.com/android/repository/sys-img/android/x86_64-33_r10.zip"
        zip_path = self.images_dir / "android-13.zip"
        
        # Download
        if not self.download_file(download_url, str(zip_path)):
            logger.warning("⚠️  Could not auto-download. Please download manually from:")
            logger.warning("    https://dl.google.com/android/repository/sys-img/android/x86_64-33_r10.zip")
            logger.warning("    Extract to 'images/' folder")
            return False
        
        # Extract
        logger.info("📦 Extracting system images...")
        try:
            with zipfile.ZipFile(zip_path, 'r') as zip_ref:
                zip_ref.extractall(self.images_dir)
            
            # Move files from nested directory
            nested_dir = self.images_dir / "x86_64" / "images"
            if nested_dir.exists():
                for file in nested_dir.glob("*"):
                    if file.name in required_files:
                        import shutil
                        shutil.move(str(file), str(self.images_dir / file.name))
                        logger.info(f"✅ Moved {file.name}")
            
            # Clean up zip
            zip_path.unlink()
            logger.info("✅ Extraction complete!")
            return True
        
        except Exception as e:
            logger.error(f"❌ Extraction failed: {e}")
            return False
    
    def check_prerequisites(self):
        """Check if all prerequisites are installed"""
        logger.info("🔍 Checking prerequisites...")
        
        # Check QEMU
        result = os.system("qemu-system-x86_64 --version >nul 2>&1")
        if result != 0:
            logger.error("❌ QEMU not found! Install from https://www.qemu.org/download/#windows")
            return False
        logger.info("✅ QEMU found")
        
        # Check ADB
        result = os.system("adb version >nul 2>&1")
        if result != 0:
            logger.warning("⚠️  ADB not found (optional but recommended)")
        else:
            logger.info("✅ ADB found")
        
        return True
    
    def create_images(self):
        """Create virtual disk images"""
        logger.info("💾 Creating virtual disk images...")
        
        if not self.images_dir.exists():
            self.images_dir.mkdir(exist_ok=True)
            logger.info(f"📁 Created {self.images_dir} directory")
        
        cfg = self.config['emulator']
        
        # Create userdata image
        userdata_path = self.images_dir / "userdata.img"
        if not userdata_path.exists():
            logger.info(f"Creating userdata image (8GB)...")
            os.system(f'qemu-img create -f qcow2 "{userdata_path}" 8G')
            logger.info(f"✅ Userdata image created")
        
        # Create SD card image
        sdcard_path = self.images_dir / "sdcard.img"
        if not sdcard_path.exists():
            logger.info(f"Creating SD card image (1GB)...")
            os.system(f'qemu-img create -f qcow2 "{sdcard_path}" 1G')
            logger.info(f"✅ SD card image created")
    
    def start_emulator(self):
        """Start the QEMU emulator"""
        if not self.check_prerequisites():
            logger.error("❌ Prerequisites check failed!")
            return False
        
        # Download system images if needed
        if not self.download_android_images():
            logger.error("❌ Android system images not available!")
            return False
        
        self.create_images()
        
        cfg = self.config['emulator']
        
        # Build QEMU command
        cmd = [
            "qemu-system-x86_64",
            "-m", str(cfg['ram_mb']),
            "-smp", f"cores={cfg['cpu_cores']}",
            "-kernel", f"images/{cfg['kernel_path']}",
            "-initrd", f"images/{cfg['ramdisk_path']}",
            "-drive", f"file=images/{cfg['system_image_path']},format=raw,index=0",
            "-drive", f"file=images/{cfg['userdata_image_path']},format=qcow2,index=1",
            "-drive", f"file=images/{cfg['sdcard_image_path']},format=qcow2,index=2",
            "-netdev", f"user,id=mynet,hostfwd=tcp::{cfg['port']}-:5555",
            "-device", "virtio-net-pci,netdev=mynet",
            "-device", "virtio-gpu-gl",
            "-display", "gtk,zoom-to-fit=on",
            "-serial", "stdio",
            "-show-cursor"
        ]
        
        logger.info("▶️  Starting QEMU emulator...")
        logger.info(f"📊 Configuration:")
        logger.info(f"   - CPU Cores: {cfg['cpu_cores']}")
        logger.info(f"   - RAM: {cfg['ram_mb']} MB")
        logger.info(f"   - Resolution: {cfg['resolution']}")
        logger.info(f"   - ADB Port: {cfg['port']}")
        
        try:
            self.process = subprocess.Popen(cmd)
            logger.info("✅ Emulator started successfully!")
            logger.info(f"🔗 ADB connection on port {cfg['port']}")
            
            # Wait for Android to boot
            logger.info("⏳ Waiting for Android to boot (30-60 seconds)...")
            time.sleep(5)
            
            # Try ADB connection
            logger.info("📱 Connecting via ADB...")
            os.system(f"adb connect localhost:{cfg['port']}")
            time.sleep(2)
            os.system("adb devices")
            
            # Wait for process
            self.process.wait()
            logger.info("⏹️  Emulator closed")
            
        except Exception as e:
            logger.error(f"❌ Failed to start emulator: {e}")
            return False
        
        return True
    
    def stop_emulator(self):
        """Stop the emulator"""
        if self.process:
            logger.info("⏹️  Stopping emulator...")
            self.process.terminate()
            self.process.wait()
            logger.info("✅ Emulator stopped")

def main():
    """Main entry point"""
    print("\n" + "="*50)
    print("  Android Gaming Emulator 🎮")
    print("  Giả lập Android")
    print("="*50 + "\n")
    
    try:
        emulator = AndroidEmulator()
        emulator.start_emulator()
    except KeyboardInterrupt:
        logger.info("\n⏹️  Shutting down...")
        emulator.stop_emulator()
    except Exception as e:
        logger.error(f"Fatal error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
