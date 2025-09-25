"""
Group 12 Bank - Hosting Deployment Script
Deploy to various hosting platforms
"""

import os
import sys
import subprocess
import platform
from pathlib import Path

def print_header():
    """Print deployment header"""
    print("🚀 GROUP 12 BANK - HOSTING DEPLOYMENT")
    print("=" * 50)

def check_requirements():
    """Check if requirements are installed"""
    print("📋 Checking requirements...")
    
    try:
        import flask
        print("✅ Flask installed")
    except ImportError:
        print("❌ Flask not installed. Installing...")
        subprocess.run([sys.executable, "-m", "pip", "install", "flask"], check=True)
    
    try:
        import gunicorn
        print("✅ Gunicorn installed")
    except ImportError:
        print("❌ Gunicorn not installed. Installing...")
        subprocess.run([sys.executable, "-m", "pip", "install", "gunicorn"], check=True)

def create_directories():
    """Create necessary directories"""
    print("📁 Creating directories...")
    
    dirs = ['data', 'logs', 'templates']
    for dir_name in dirs:
        Path(dir_name).mkdir(exist_ok=True)
        print(f"✅ Created {dir_name}/")

def run_local():
    """Run locally for testing"""
    print("🏠 Running locally...")
    print("📍 Access at: http://localhost:5000")
    print("🛑 Press Ctrl+C to stop")
    
    os.system("python web_app.py")

def run_production():
    """Run in production mode"""
    print("🏭 Running in production mode...")
    print("📍 Access at: http://localhost:5000")
    print("🛑 Press Ctrl+C to stop")
    
    os.system("gunicorn --bind 0.0.0.0:5000 --workers 4 --timeout 120 web_app:app")

def docker_deploy():
    """Deploy using Docker"""
    print("🐳 Deploying with Docker...")
    
    # Build Docker image
    print("🔨 Building Docker image...")
    subprocess.run(["docker", "build", "-t", "group12-bank", "."], check=True)
    
    # Run Docker container
    print("🚀 Starting Docker container...")
    subprocess.run([
        "docker", "run", "-d", 
        "-p", "5000:5000", 
        "--name", "group12-bank-app",
        "--restart", "unless-stopped",
        "group12-bank"
    ], check=True)
    
    print("✅ Docker container started!")
    print("📍 Access at: http://localhost:5000")
    print("📋 To stop: docker stop group12-bank-app")
    print("📋 To remove: docker rm group12-bank-app")

def docker_compose_deploy():
    """Deploy using Docker Compose"""
    print("🐳 Deploying with Docker Compose...")
    
    subprocess.run(["docker-compose", "up", "-d", "--build"], check=True)
    
    print("✅ Docker Compose deployment complete!")
    print("📍 Access at: http://localhost:5000")
    print("📋 To stop: docker-compose down")

def show_hosting_options():
    """Show hosting platform options"""
    print("\n🌐 HOSTING PLATFORM OPTIONS:")
    print("=" * 40)
    print("1. 🏠 Local Development")
    print("2. 🏭 Local Production")
    print("3. 🐳 Docker")
    print("4. 🐳 Docker Compose")
    print("5. ☁️  Cloud Deployment Guide")
    print("=" * 40)

def show_cloud_guide():
    """Show cloud deployment guide"""
    print("\n☁️  CLOUD DEPLOYMENT GUIDE:")
    print("=" * 40)
    
    print("\n🚀 HEROKU:")
    print("1. Install Heroku CLI")
    print("2. heroku login")
    print("3. heroku create group12-bank")
    print("4. git push heroku main")
    print("5. heroku open")
    
    print("\n☁️  RAILWAY:")
    print("1. Connect GitHub repository")
    print("2. Select web_app.py as entry point")
    print("3. Deploy automatically")
    
    print("\n🐳 DIGITAL OCEAN APP PLATFORM:")
    print("1. Create new app")
    print("2. Connect GitHub repository")
    print("3. Use Dockerfile for deployment")
    
    print("\n🔧 ENVIRONMENT VARIABLES:")
    print("FLASK_ENV=production")
    print("PORT=5000")

def main():
    """Main deployment function"""
    print_header()
    
    # Check requirements
    check_requirements()
    
    # Create directories
    create_directories()
    
    # Show options
    show_hosting_options()
    
    while True:
        try:
            choice = input("\n🎯 Select deployment option (1-5): ").strip()
            
            if choice == "1":
                run_local()
                break
            elif choice == "2":
                run_production()
                break
            elif choice == "3":
                docker_deploy()
                break
            elif choice == "4":
                docker_compose_deploy()
                break
            elif choice == "5":
                show_cloud_guide()
                break
            else:
                print("❌ Invalid choice. Please select 1-5.")
                
        except KeyboardInterrupt:
            print("\n👋 Deployment cancelled.")
            break
        except Exception as e:
            print(f"❌ Error: {e}")

if __name__ == "__main__":
    main()
