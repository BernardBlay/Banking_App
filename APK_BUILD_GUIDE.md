# 📱 GROUP 12 BANK - APK BUILD GUIDE

## 🚀 QUICK START - BUILD APK NOW

### Option 1: Automated Build (Recommended)
```bash
python build_apk.py
```
- Interactive menu with all options
- Automatic dependency installation
- Guided APK generation

### Option 2: Manual Build
```bash
# Install dependencies
pip install -r requirements_mobile.txt

# Test mobile app
python test_mobile.py

# Build APK
buildozer android debug
```

## 📋 SYSTEM REQUIREMENTS

### For Linux (Recommended)
```bash
# Install system dependencies
sudo apt-get update
sudo apt-get install python3-pip python3-dev
sudo apt-get install build-essential libssl-dev libffi-dev
sudo apt-get install libxml2-dev libxslt1-dev
sudo apt-get install git zip unzip openjdk-8-jdk
sudo apt-get install autoconf libtool pkg-config
sudo apt-get install zlib1g-dev libncurses5-dev
sudo apt-get install libncursesw5-dev libtinfo5
sudo apt-get install cmake libffi-dev libssl-dev

# Install Android SDK and NDK
# Download from: https://developer.android.com/studio
```

### For Windows
- Use WSL (Windows Subsystem for Linux)
- Or use GitHub Actions for cloud building

### For macOS
```bash
# Install Xcode command line tools
xcode-select --install

# Install Homebrew
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# Install dependencies
brew install python3 openjdk@8
```

## 🔧 STEP-BY-STEP BUILD PROCESS

### 1. Install Python Dependencies
```bash
pip install -r requirements_mobile.txt
```

### 2. Test Mobile App
```bash
python test_mobile.py
```

### 3. Setup Buildozer
```bash
# Initialize buildozer (first time only)
buildozer init

# Or use our pre-configured buildozer.spec
```

### 4. Build APK
```bash
# Debug APK (faster, larger)
buildozer android debug

# Release APK (optimized, smaller)
buildozer android release
```

### 5. Find Your APK
```bash
# APK will be in:
ls bin/*.apk
# or
ls .buildozer/android/platform/build-*/dists/group12bank/bin/*.apk
```

## 📱 MOBILE APP FEATURES

### ✅ Banking Features
- **User Authentication** - Login/Register
- **Dashboard** - Account overview
- **Account Management** - Multiple accounts
- **Money Transfer** - Send/receive money
- **Transaction History** - View past transactions
- **Mobile-Optimized UI** - Touch-friendly interface

### ✅ Technical Features
- **Kivy Framework** - Cross-platform mobile development
- **Responsive Design** - Works on all screen sizes
- **Native Performance** - Compiled to native code
- **Offline Support** - Works without internet
- **Secure Storage** - Encrypted user data

## 🎯 BUILD OPTIONS

### Debug APK
- **Use for**: Testing and development
- **Size**: Larger (~50-100MB)
- **Build time**: 10-30 minutes
- **Features**: Debug info, logging

### Release APK
- **Use for**: Production deployment
- **Size**: Smaller (~20-50MB)
- **Build time**: 15-45 minutes
- **Features**: Optimized, obfuscated

## ☁️ CLOUD BUILDING (Alternative)

### GitHub Actions
```yaml
# .github/workflows/build-apk.yml
name: Build APK
on: [push]
jobs:
  build:
    runs-on: ubuntu-latest
    steps:
    - uses: actions/checkout@v2
    - name: Set up Python
      uses: actions/setup-python@v2
      with:
        python-version: 3.9
    - name: Install dependencies
      run: |
        pip install -r requirements_mobile.txt
        pip install buildozer
    - name: Build APK
      run: buildozer android debug
    - name: Upload APK
      uses: actions/upload-artifact@v2
      with:
        name: app-debug.apk
        path: bin/*.apk
```

### GitLab CI
```yaml
# .gitlab-ci.yml
build_apk:
  image: python:3.9
  before_script:
    - pip install -r requirements_mobile.txt
    - pip install buildozer
  script:
    - buildozer android debug
  artifacts:
    paths:
      - bin/*.apk
```

## 🚀 DEPLOYMENT OPTIONS

### 1. Direct Installation
```bash
# Install on connected Android device
adb install path/to/your.apk
```

### 2. Google Play Store
1. Create Google Play Console account
2. Upload APK
3. Fill store listing
4. Submit for review

### 3. Alternative Stores
- **F-Droid** (Open source)
- **Samsung Galaxy Store**
- **Amazon Appstore**
- **APKMirror** (Direct download)

### 4. Enterprise Distribution
- **Firebase App Distribution**
- **Microsoft Intune**
- **Custom enterprise stores**

## 🔧 TROUBLESHOOTING

### Common Issues

#### Build Fails
```bash
# Clean and rebuild
buildozer android clean
buildozer android debug
```

#### Missing Dependencies
```bash
# Install all requirements
pip install --upgrade -r requirements_mobile.txt
```

#### Java/Android SDK Issues
```bash
# Set environment variables
export JAVA_HOME=/path/to/java
export ANDROID_HOME=/path/to/android-sdk
export ANDROID_NDK_HOME=/path/to/android-ndk
```

#### Permission Issues
```bash
# Fix permissions
chmod +x buildozer.spec
sudo chown -R $USER:$USER ~/.buildozer
```

## 📊 APP SPECIFICATIONS

### Package Info
- **Package Name**: com.group12.bank
- **App Name**: Group 12 Bank
- **Version**: 1.0.0
- **Target SDK**: 33
- **Min SDK**: 21

### Permissions
- **INTERNET** - Online banking features
- **WRITE_EXTERNAL_STORAGE** - Save data
- **READ_EXTERNAL_STORAGE** - Access data
- **ACCESS_NETWORK_STATE** - Network monitoring

### Architecture Support
- **ARM64** - Modern 64-bit devices
- **ARMv7** - Older 32-bit devices

## 🎉 SUCCESS CHECKLIST

- ✅ **Mobile app tested** - `python test_mobile.py`
- ✅ **Dependencies installed** - All requirements met
- ✅ **Buildozer configured** - buildozer.spec ready
- ✅ **APK generated** - Debug or release APK created
- ✅ **APK tested** - Installed and tested on device
- ✅ **Ready for distribution** - Upload to store or distribute

## 🚀 BUILD NOW!

**Choose your method:**

1. **🤖 Automated**: `python build_apk.py`
2. **🔧 Manual**: Follow step-by-step guide
3. **☁️ Cloud**: Use GitHub Actions or GitLab CI

**Your Group 12 Bank mobile app will be ready as an APK! 📱🏦**

---

**Group 12 Bank** - Now available as a native Android app! 🎉
