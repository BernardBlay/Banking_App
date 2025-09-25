"""
Group 12 Bank - Windows APK Build Solution
Alternative build methods for Windows users
"""

import os
import sys
import subprocess
import platform
from pathlib import Path

def print_header():
    """Print build header"""
    print("📱 GROUP 12 BANK - WINDOWS APK BUILD")
    print("=" * 50)

def check_wsl():
    """Check if WSL is available"""
    print("🔍 Checking for WSL...")
    
    try:
        result = subprocess.run(['wsl', '--version'], 
                              capture_output=True, text=True, timeout=10)
        if result.returncode == 0:
            print("✅ WSL detected")
            return True
        else:
            print("❌ WSL not available")
            return False
    except (subprocess.TimeoutExpired, FileNotFoundError):
        print("❌ WSL not available")
        return False

def build_with_wsl():
    """Build APK using WSL"""
    print("🐧 Building APK with WSL...")
    
    try:
        # Copy files to WSL
        print("📁 Preparing WSL environment...")
        subprocess.run(['wsl', 'mkdir', '-p', '~/banking-app'], check=True)
        subprocess.run(['wsl', 'cp', '-r', '.', '~/banking-app/'], check=True)
        
        # Install dependencies in WSL
        print("📦 Installing dependencies in WSL...")
        subprocess.run([
            'wsl', 'bash', '-c', 
            'cd ~/banking-app && pip3 install -r requirements_mobile.txt'
        ], check=True)
        
        # Install buildozer in WSL
        print("🔧 Installing buildozer in WSL...")
        subprocess.run([
            'wsl', 'bash', '-c',
            'cd ~/banking-app && pip3 install buildozer'
        ], check=True)
        
        # Build APK in WSL
        print("🔨 Building APK in WSL...")
        print("⏳ This may take 20-40 minutes...")
        
        subprocess.run([
            'wsl', 'bash', '-c',
            'cd ~/banking-app && buildozer android debug'
        ], check=True)
        
        # Copy APK back to Windows
        print("📱 Copying APK to Windows...")
        subprocess.run([
            'wsl', 'cp', '~/banking-app/bin/*.apk', '.'
        ], check=True)
        
        print("✅ APK built successfully with WSL!")
        return True
        
    except subprocess.CalledProcessError as e:
        print(f"❌ WSL build failed: {e}")
        return False

def setup_github_actions():
    """Setup GitHub Actions for cloud building"""
    print("☁️  Setting up GitHub Actions for cloud building...")
    
    # Create .github directory if it doesn't exist
    github_dir = Path('.github/workflows')
    github_dir.mkdir(parents=True, exist_ok=True)
    
    # Check if workflow file exists
    workflow_file = github_dir / 'build-apk.yml'
    if workflow_file.exists():
        print("✅ GitHub Actions workflow already exists")
    else:
        print("❌ GitHub Actions workflow not found")
        print("💡 Run the main build script to create it")
        return False
    
    print("\n🚀 GitHub Actions Setup Instructions:")
    print("1. Commit and push your code to GitHub")
    print("2. Go to your repository on GitHub")
    print("3. Click 'Actions' tab")
    print("4. Select 'Build Group 12 Bank APK' workflow")
    print("5. Click 'Run workflow'")
    print("6. Wait for the build to complete")
    print("7. Download the APK from the Actions artifacts")
    
    return True

def create_docker_build():
    """Create Docker build solution"""
    print("🐳 Creating Docker build solution...")
    
    # Create Dockerfile for Android build
    dockerfile_content = """
FROM ubuntu:20.04

# Set environment variables
ENV DEBIAN_FRONTEND=noninteractive
ENV ANDROID_HOME=/opt/android-sdk
ENV ANDROID_SDK_ROOT=/opt/android-sdk
ENV PATH=$PATH:$ANDROID_HOME/tools:$ANDROID_HOME/platform-tools

# Install dependencies
RUN apt-get update && apt-get install -y \\
    python3 python3-pip python3-dev \\
    build-essential libssl-dev libffi-dev \\
    libxml2-dev libxslt1-dev \\
    git zip unzip openjdk-8-jdk \\
    autoconf libtool pkg-config \\
    zlib1g-dev libncurses5-dev \\
    libncursesw5-dev libtinfo5 \\
    cmake libffi-dev libssl-dev \\
    wget curl

# Install Android SDK
RUN mkdir -p $ANDROID_HOME && \\
    cd $ANDROID_HOME && \\
    wget https://dl.google.com/android/repository/commandlinetools-linux-9477386_latest.zip && \\
    unzip commandlinetools-linux-9477386_latest.zip && \\
    rm commandlinetools-linux-9477386_latest.zip && \\
    mkdir -p $ANDROID_HOME/cmdline-tools/latest && \\
    mv cmdline-tools/* $ANDROID_HOME/cmdline-tools/latest/

# Set working directory
WORKDIR /app

# Copy requirements and install Python dependencies
COPY requirements_mobile.txt .
RUN pip3 install -r requirements_mobile.txt
RUN pip3 install buildozer

# Copy application code
COPY . .

# Build APK
CMD ["buildozer", "android", "debug"]
"""
    
    with open('Dockerfile.android', 'w') as f:
        f.write(dockerfile_content)
    
    print("✅ Dockerfile created: Dockerfile.android")
    print("\n🐳 Docker Build Instructions:")
    print("1. Build Docker image: docker build -f Dockerfile.android -t group12bank-android .")
    print("2. Run build: docker run -v $(pwd)/bin:/app/bin group12bank-android")
    print("3. Find APK in bin/ directory")
    
    return True

def show_alternative_methods():
    """Show alternative build methods"""
    print("\n🔄 ALTERNATIVE BUILD METHODS:")
    print("=" * 40)
    
    print("\n1. ☁️  GitHub Actions (Recommended)")
    print("   - Push code to GitHub")
    print("   - Use Actions tab to build APK")
    print("   - Download APK from artifacts")
    
    print("\n2. 🐧 WSL (Windows Subsystem for Linux)")
    print("   - Install WSL from Microsoft Store")
    print("   - Use Linux environment for building")
    print("   - Better compatibility with buildozer")
    
    print("\n3. 🐳 Docker")
    print("   - Use Docker Desktop for Windows")
    print("   - Build in Linux container")
    print("   - Isolated build environment")
    
    print("\n4. 💻 Virtual Machine")
    print("   - Install Ubuntu VM")
    print("   - Build APK in Linux environment")
    print("   - Full Linux compatibility")
    
    print("\n5. 🌐 Online Build Services")
    print("   - GitHub Codespaces")
    print("   - GitLab CI/CD")
    print("   - Custom cloud builders")

def main():
    """Main Windows build function"""
    print_header()
    
    print("🪟 Windows detected - APK building requires Linux environment")
    print("💡 Here are your options:")
    
    # Check for WSL
    if check_wsl():
        choice = input("\n🎯 Use WSL to build APK? (y/n): ").strip().lower()
        if choice in ['y', 'yes']:
            if build_with_wsl():
                print("\n🎉 APK built successfully!")
                return
    
    # Show alternative methods
    print("\n🔄 Alternative build methods:")
    print("1. Setup GitHub Actions (Cloud build)")
    print("2. Create Docker build solution")
    print("3. Show all alternative methods")
    print("4. Exit")
    
    while True:
        try:
            choice = input("\n🎯 Select option (1-4): ").strip()
            
            if choice == "1":
                setup_github_actions()
                break
            elif choice == "2":
                create_docker_build()
                break
            elif choice == "3":
                show_alternative_methods()
                break
            elif choice == "4":
                print("👋 Build setup cancelled.")
                break
            else:
                print("❌ Invalid choice. Please select 1-4.")
                
        except KeyboardInterrupt:
            print("\n👋 Build setup cancelled.")
            break
        except Exception as e:
            print(f"❌ Error: {e}")

if __name__ == "__main__":
    main()

