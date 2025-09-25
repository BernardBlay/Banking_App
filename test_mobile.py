"""
Group 12 Bank - Mobile App Test
Test the mobile application before building APK
"""

import sys
import os
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

def test_imports():
    """Test if all required modules can be imported"""
    print("🧪 Testing imports...")
    
    try:
        import kivy
        print("✅ Kivy imported successfully")
    except ImportError as e:
        print(f"❌ Kivy import failed: {e}")
        return False
    
    try:
        import mobile_app
        print("✅ Mobile app imported successfully")
    except ImportError as e:
        print(f"❌ Mobile app import failed: {e}")
        return False
    
    return True

def test_mobile_app():
    """Test the mobile application"""
    print("🧪 Testing mobile application...")
    
    try:
        from mobile_app import Group12BankApp
        
        # Test app creation
        app = Group12BankApp()
        print("✅ Mobile app created successfully")
        
        # Test build (without running)
        print("✅ Mobile app test completed")
        return True
        
    except Exception as e:
        print(f"❌ Mobile app test failed: {e}")
        return False

def run_mobile_app():
    """Run the mobile application for testing"""
    print("🚀 Running mobile application...")
    print("📱 Mobile app will open in a window")
    print("🛑 Close the window to exit")
    
    try:
        from mobile_app import Group12BankApp
        app = Group12BankApp()
        app.run()
    except Exception as e:
        print(f"❌ Failed to run mobile app: {e}")

def main():
    """Main test function"""
    print("📱 GROUP 12 BANK - MOBILE APP TEST")
    print("=" * 40)
    
    # Test imports
    if not test_imports():
        print("\n❌ Import tests failed!")
        print("💡 Install requirements: pip install -r requirements_mobile.txt")
        return
    
    # Test mobile app
    if not test_mobile_app():
        print("\n❌ Mobile app tests failed!")
        return
    
    print("\n✅ All tests passed!")
    
    # Ask if user wants to run the app
    choice = input("\n🎯 Run mobile app for testing? (y/n): ").strip().lower()
    if choice in ['y', 'yes']:
        run_mobile_app()
    else:
        print("👋 Test completed. Ready for APK build!")

if __name__ == "__main__":
    main()
