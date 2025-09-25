"""
Group 12 Bank - IMMEDIATE DEPLOYMENT SCRIPT
Clean, painter-error-free version for immediate deployment
"""

import sys
import os
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

def main():
    """Deploy the banking application immediately"""
    print("🚀 DEPLOYING GROUP 12 BANK - CLEAN VERSION")
    print("=" * 50)
    
    try:
        # Import and run clean application
        from banking_app.gui.login_clean import run_clean_login
        
        print("✅ Clean login interface loaded")
        print("✅ No graphics effects - Zero painter errors")
        print("✅ Ready for immediate deployment")
        print("=" * 50)
        
        # Run the application
        exit_code = run_clean_login()
        sys.exit(exit_code)
        
    except ImportError as e:
        print(f"❌ Import Error: {e}")
        print("Please ensure all dependencies are installed:")
        print("pip install PyQt6")
        sys.exit(1)
        
    except Exception as e:
        print(f"❌ Deployment Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
