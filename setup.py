#!/usr/bin/env python3
"""
Setup script for Hospital Management System
This script helps set up the application for first-time use.
"""

import os
import sys
import subprocess
from pathlib import Path

def run_command(command, description):
    """Run a command and handle errors"""
    print(f"🔄 {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} completed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} failed: {e.stderr}")
        return False

def create_env_file():
    """Create .env file from template"""
    env_file = Path(".env")
    env_example = Path(".env.example")
    
    if env_file.exists():
        print("✅ .env file already exists")
        return True
    
    if env_example.exists():
        print("📝 Creating .env file from template...")
        with open(env_example, 'r') as f:
            content = f.read()
        
        with open(env_file, 'w') as f:
            f.write(content)
        
        print("✅ .env file created successfully")
        print("⚠️  Please edit .env file with your database credentials before running the app")
        return True
    else:
        print("❌ .env.example file not found")
        return False

def install_dependencies():
    """Install Python dependencies"""
    return run_command("pip install -r requirements.txt", "Installing Python dependencies")

def check_database_connection():
    """Check if database connection is configured"""
    env_file = Path(".env")
    if not env_file.exists():
        print("❌ .env file not found. Please create it first.")
        return False
    
    with open(env_file, 'r') as f:
        content = f.read()
        
    if "postgresql://username:password@localhost/hospital_db" in content:
        print("⚠️  Please update DATABASE_URL in .env file with your actual PostgreSQL credentials")
        return False
    
    print("✅ Database configuration looks good")
    return True

def main():
    """Main setup function"""
    print("🏥 Hospital Management System Setup")
    print("=" * 50)
    
    # Check if we're in the right directory
    if not Path("index.py").exists():
        print("❌ Please run this script from the Hospital Management System directory")
        sys.exit(1)
    
    # Create .env file
    if not create_env_file():
        sys.exit(1)
    
    # Install dependencies
    if not install_dependencies():
        print("❌ Failed to install dependencies")
        sys.exit(1)
    
    # Check database configuration
    check_database_connection()
    
    print("\n🎉 Setup completed!")
    print("\n📋 Next steps:")
    print("1. Edit .env file with your PostgreSQL database credentials")
    print("2. Make sure PostgreSQL is running")
    print("3. Run: python index.py")
    print("4. Open your browser to: http://localhost:5000")
    print("\n📖 For detailed instructions, see README.md")

if __name__ == "__main__":
    main()
