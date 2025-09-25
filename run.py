"""
Group 12 Bank - Main Application Entry Point
Deployment-ready application launcher
"""

import sys
import os
from pathlib import Path

# Add the project root to Python path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

# Import deployment configuration
try:
    from deployment_config import (
        validate_config, print_config, IS_PRODUCTION,
        ENABLE_ERROR_HANDLING, ENABLE_PERFORMANCE_MONITORING
    )
    DEPLOYMENT_CONFIG_AVAILABLE = True
except ImportError:
    DEPLOYMENT_CONFIG_AVAILABLE = False
    IS_PRODUCTION = False
    ENABLE_ERROR_HANDLING = True
    ENABLE_PERFORMANCE_MONITORING = True


def setup_environment():
    """Setup application environment"""
    # Validate configuration if available
    if DEPLOYMENT_CONFIG_AVAILABLE:
        errors = validate_config()
        if errors:
            print("Configuration Errors:")
            for error in errors:
                print(f"  - {error}")
            return False
        
        print_config()
    
    # Set environment variables
    if IS_PRODUCTION:
        os.environ['QT_AUTO_SCREEN_SCALE_FACTOR'] = '1'
        os.environ['QT_SCALE_FACTOR'] = '1'
    
    return True


def main():
    """Main application entry point"""
    print(f"Starting {project_root.name}...")
    
    # Setup environment
    if not setup_environment():
        print("Failed to setup environment. Exiting.")
        sys.exit(1)
    
    try:
        # Import and run the application
        from banking_app.gui.app import run_app
        
        # Set application metadata
        if DEPLOYMENT_CONFIG_AVAILABLE:
            from deployment_config import APP_NAME, APP_VERSION
            print(f"Launching {APP_NAME} v{APP_VERSION}")
        
        # Run the application
        run_app()
        
    except ImportError as e:
        print(f"Import Error: {e}")
        print("Please ensure all dependencies are installed:")
        print("  pip install -r requirements.txt")
        sys.exit(1)
        
    except Exception as e:
        print(f"Application Error: {e}")
        if IS_PRODUCTION:
            print("An unexpected error occurred. Please contact support.")
        else:
            print("Development mode - showing full error:")
            import traceback
            traceback.print_exc()
        sys.exit(1)


if __name__ == '__main__':
    main()