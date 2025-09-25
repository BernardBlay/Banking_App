"""
Group 12 Bank - APK Build Script
Automated script to build Android APK
"""

import os
import sys
import subprocess
import platform
from pathlib import Path

def print_header():
    """Print build header"""
    print("📱 GROUP 12 BANK - APK BUILD SCRIPT")
    print("=" * 50)

def check_requirements():
    """Check if requirements are installed"""
    print("📋 Checking requirements...")
    
    try:
        import kivy
        print("✅ Kivy installed")
    except ImportError:
        print("❌ Kivy not installed. Installing...")
        subprocess.run([sys.executable, "-m", "pip", "install", "kivy"], check=True)
    
    try:
        import buildozer
        print("✅ Buildozer installed")
    except ImportError:
        print("❌ Buildozer not installed. Installing...")
        subprocess.run([sys.executable, "-m", "pip", "install", "buildozer"], check=True)

def check_system_requirements():
    """Check system requirements for Android build"""
    print("🔍 Checking system requirements...")
    
    system = platform.system().lower()
    
    if system == "linux":
        print("✅ Linux detected - optimal for Android builds")
        return True
    elif system == "darwin":  # macOS
        print("⚠️  macOS detected - Android builds may have issues")
        print("   Consider using Linux or WSL for better compatibility")
        return True
    elif system == "windows":
        print("⚠️  Windows detected - Android builds may have issues")
        print("   Consider using WSL or Linux for better compatibility")
        return True
    else:
        print(f"❓ Unknown system: {system}")
        return False

def install_dependencies():
    """Install mobile dependencies"""
    print("📦 Installing mobile dependencies...")
    
    try:
        subprocess.run([
            sys.executable, "-m", "pip", "install", 
            "-r", "requirements_mobile.txt"
        ], check=True)
        print("✅ Dependencies installed")
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install dependencies: {e}")
        return False
    
    return True

def setup_buildozer():
    """Setup buildozer configuration"""
    print("⚙️  Setting up buildozer...")
    
    # Check if buildozer.spec exists
    if not Path("buildozer.spec").exists():
        print("❌ buildozer.spec not found!")
        return False
    
    print("✅ buildozer.spec found")
    return True

def build_debug_apk():
    """Build debug APK"""
    print("🔨 Building debug APK...")
    print("⏳ This may take 10-30 minutes for first build...")
    
    try:
        # Clean previous builds
        subprocess.run(["buildozer", "android", "clean"], check=False)
        
        # Build debug APK
        result = subprocess.run([
            "buildozer", "android", "debug"
        ], check=True)
        
        print("✅ Debug APK built successfully!")
        return True
        
    except subprocess.CalledProcessError as e:
        print(f"❌ Build failed: {e}")
        return False

def build_release_apk():
    """Build release APK"""
    print("🔨 Building release APK...")
    print("⏳ This may take 15-45 minutes...")
    
    try:
        # Clean previous builds
        subprocess.run(["buildozer", "android", "clean"], check=False)
        
        # Build release APK
        result = subprocess.run([
            "buildozer", "android", "release"
        ], check=True)
        
        print("✅ Release APK built successfully!")
        return True
        
    except subprocess.CalledProcessError as e:
        print(f"❌ Build failed: {e}")
        return False

def find_apk():
    """Find the generated APK"""
    print("🔍 Looking for generated APK...")
    
    # Common APK locations
    apk_locations = [
        "bin/",
        ".buildozer/android/platform/build-*/dists/group12bank/bin/",
        ".buildozer/android/platform/build-*/dists/group12bank/build/outputs/apk/debug/",
        ".buildozer/android/platform/build-*/dists/group12bank/build/outputs/apk/release/"
    ]
    
    for location in apk_locations:
        apk_path = Path(location)
        if apk_path.exists():
            for apk_file in apk_path.glob("*.apk"):
                print(f"✅ APK found: {apk_file}")
                print(f"📁 Full path: {apk_file.absolute()}")
                return str(apk_file)
    
    print("❌ APK not found in expected locations")
    return None

def show_instructions():
    """Show build instructions"""
    print("\n📱 BUILD INSTRUCTIONS:")
    print("=" * 40)
    print("1. 📋 Install system dependencies:")
    print("   - Java Development Kit (JDK 8 or 11)")
    print("   - Android SDK")
    print("   - Android NDK")
    print("   - Python 3.8+")
    
    print("\n2. 🐧 For Linux (Recommended):")
    print("   sudo apt-get install python3-pip python3-dev")
    print("   sudo apt-get install build-essential libssl-dev libffi-dev")
    print("   sudo apt-get install libxml2-dev libxslt1-dev")
    
    print("\n3. 🔧 First-time setup:")
    print("   buildozer android init")
    print("   buildozer android debug")
    
    print("\n4. 📱 Install APK on device:")
    print("   adb install path/to/your.apk")
    
    print("\n5. 🚀 Alternative: Use online builders")
    print("   - GitHub Actions")
    print("   - GitLab CI")
    print("   - Buildozer cloud services")

def main():
    """Main build function"""
    print_header()
    
    # Check system
    if not check_system_requirements():
        print("❌ System requirements not met")
        show_instructions()
        return
    
    # Check Python requirements
    check_requirements()
    
    # Install dependencies
    if not install_dependencies():
        print("❌ Failed to install dependencies")
        return
    
    # Setup buildozer
    if not setup_buildozer():
        print("❌ Buildozer setup failed")
        return
    
    # Show build options
    print("\n🎯 BUILD OPTIONS:")
    print("1. 🔨 Build Debug APK (faster, larger)")
    print("2. 🏭 Build Release APK (optimized, smaller)")
    print("3. 📋 Show detailed instructions")
    print("4. ❌ Exit")
    
    while True:
        try:
            choice = input("\n🎯 Select option (1-4): ").strip()
            
            if choice == "1":
                if build_debug_apk():
                    apk_path = find_apk()
                    if apk_path:
                        print(f"\n🎉 SUCCESS! APK ready: {apk_path}")
                break
            elif choice == "2":
                if build_release_apk():
                    apk_path = find_apk()
                    if apk_path:
                        print(f"\n🎉 SUCCESS! APK ready: {apk_path}")
                break
            elif choice == "3":
                show_instructions()
                break
            elif choice == "4":
                print("👋 Build cancelled.")
                break
            else:
                print("❌ Invalid choice. Please select 1-4.")
                
        except KeyboardInterrupt:
            print("\n👋 Build cancelled.")
            break
        except Exception as e:
            print(f"❌ Error: {e}")

if __name__ == "__main__":
    main()
